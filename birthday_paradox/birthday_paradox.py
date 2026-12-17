
import numpy as np
import math
import matplotlib.pyplot as plt
import csv


# ============================================================
# 1. USER INPUT
# ============================================================

max_people = int(input("Enter maximum group size (2-365): "))
total_simulations = int(input("Enter number of simulations: "))

if max_people < 2 or max_people > 365:
    print("Group size must be between 2 and 365.")

elif total_simulations <= 0:
    print("Number of simulations must be positive.")

else:

    # ========================================================
    # 2. INITIALIZE VARIABLES
    # ========================================================

    group_sizes = np.arange(2, max_people + 1)

    matches = np.zeros(max_people + 1, dtype=int)
    exactly_one_pair = np.zeros(max_people + 1, dtype=int)
    total_matching_pairs = np.zeros(max_people + 1, dtype=int)

    rng = np.random.default_rng()

    # ========================================================
    # 3. RUN OPTIMISED SIMULATIONS
    # ========================================================

    for _ in range(total_simulations):

        # Generate birthdays once for the largest group.
        birthdays = rng.integers(
            1,
            366,
            size=max_people
        )

        # Track birthday frequencies as people are added.
        counts = np.zeros(366, dtype=int)

        current_pairs = 0

        for people in range(1, max_people + 1):

            birthday = birthdays[people - 1]

            # Every previous person with this birthday
            # creates one additional matching pair.
            current_pairs += counts[birthday]

            counts[birthday] += 1

            if people >= 2:

                if current_pairs >= 1:
                    matches[people] += 1

                if current_pairs == 1:
                    exactly_one_pair[people] += 1

                total_matching_pairs[people] += current_pairs

    # ========================================================
    # 4. CALCULATE EXPERIMENTAL RESULTS
    # ========================================================

    experimental_probabilities = (
        matches[group_sizes] / total_simulations * 100
    )

    exactly_one_pair_experimental = (
        exactly_one_pair[group_sizes] / total_simulations * 100
    )

    experimental_expected_pairs = (
        total_matching_pairs[group_sizes] / total_simulations
    )

    # ========================================================
    # 5. CALCULATE THEORETICAL RESULTS
    # ========================================================

    theoretical_probabilities = []
    exactly_one_pair_theoretical = []
    theoretical_expected_pairs = []

    probability_no_match = 1.0

    for people in group_sizes:

        # Probability of no matching birthdays.
        probability_no_match *= (366 - people) / 365

        theoretical_match = 1 - probability_no_match

        theoretical_probabilities.append(
            theoretical_match * 100
        )

        # Exactly one matching pair.
        one_pair_probability = (
        math.comb(people, 2) / 365
        )

        for i in range(people - 2):
            one_pair_probability *= (364 - i) / 365

        one_pair_probability *= 1 / 365

        exactly_one_pair_theoretical.append(
            one_pair_probability * 100
        )

        # Expected number of matching pairs.
        expected_pairs = math.comb(people, 2) / 365

        theoretical_expected_pairs.append(
            expected_pairs
        )

    theoretical_probabilities = np.array(
        theoretical_probabilities
    )

    exactly_one_pair_theoretical = np.array(
        exactly_one_pair_theoretical
    )

    theoretical_expected_pairs = np.array(
        theoretical_expected_pairs
    )

    # ========================================================
    # 6. FIND 50% PROBABILITY THRESHOLD
    # ========================================================

    threshold_indices = np.where(
        theoretical_probabilities >= 50
    )[0]

    if len(threshold_indices) > 0:

        threshold_index = threshold_indices[0]
        threshold_people = group_sizes[threshold_index]

    else:
        threshold_people = None

    # ========================================================
    # 7. SAVE RESULTS TO CSV
    # ========================================================

    with open(
        "birthday_paradox_results.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "People",
            "Experimental Match (%)",
            "Theoretical Match (%)",
            "Experimental Exactly One Pair (%)",
            "Theoretical Exactly One Pair (%)",
            "Experimental Expected Pairs",
            "Theoretical Expected Pairs"
        ])

        for i, people in enumerate(group_sizes):

            writer.writerow([
                people,
                round(experimental_probabilities[i], 4),
                round(theoretical_probabilities[i], 4),
                round(exactly_one_pair_experimental[i], 4),
                round(exactly_one_pair_theoretical[i], 4),
                round(experimental_expected_pairs[i], 4),
                round(theoretical_expected_pairs[i], 4)
            ])

    # ========================================================
    # 8. DISPLAY SUMMARY
    # ========================================================

    print("\n" + "=" * 50)
    print("       BIRTHDAY PARADOX SUMMARY")
    print("=" * 50)

    print(f"Maximum group size: {max_people}")
    print(f"Simulations per group: {total_simulations}")

    if max_people >= 23:

        index = 23 - 2

        print("\nRESULT FOR 23 PEOPLE")
        print("-" * 50)

        print(
            f"Experimental probability: "
            f"{experimental_probabilities[index]:.2f}%"
        )

        print(
            f"Theoretical probability: "
            f"{theoretical_probabilities[index]:.2f}%"
        )

    print("\n50% PROBABILITY THRESHOLD")
    print("-" * 50)

    if threshold_people is not None:

        index = threshold_people - 2

        print(f"Minimum group size: {threshold_people}")

        print(
            f"Theoretical probability: "
            f"{theoretical_probabilities[index]:.2f}%"
        )

    else:
        print("50% threshold not reached.")

    print("\nFILES GENERATED")
    print("-" * 50)
    print("1. birthday_paradox_results.csv")
    print("2. birthday_paradox_graph.png")
    print("3. birthday_expected_pairs.png")

    # ========================================================
    # 9. PROBABILITY COMPARISON GRAPH
    # ========================================================

    plt.figure(figsize=(12, 7))

    plt.plot(
        group_sizes,
        experimental_probabilities,
        marker="o",
        markersize=3,
        label="Experimental: At Least One Match"
    )

    plt.plot(
        group_sizes,
        theoretical_probabilities,
        linestyle="--",
        label="Theoretical: At Least One Match"
    )

    plt.plot(
        group_sizes,
        exactly_one_pair_experimental,
        marker="s",
        markersize=3,
        label="Experimental: Exactly One Pair"
    )

    plt.plot(
        group_sizes,
        exactly_one_pair_theoretical,
        linestyle=":",
        label="Theoretical: Exactly One Pair"
    )

    plt.axhline(
        y=50,
        linestyle="-.",
        label="50% Probability"
    )

    if threshold_people is not None:

        index = threshold_people - 2

        plt.scatter(
            threshold_people,
            theoretical_probabilities[index],
            s=100,
            zorder=5,
            label=f"50% Threshold: {threshold_people} People"
        )

        plt.axvline(
            x=threshold_people,
            linestyle="--",
            alpha=0.5
        )

        plt.annotate(
            f"{threshold_people} people",
            xy=(
                threshold_people,
                theoretical_probabilities[index]
            ),
            xytext=(
                threshold_people + 5,
                theoretical_probabilities[index] - 15
            ),
            arrowprops=dict(arrowstyle="->")
        )

    plt.xlabel("Number of People")
    plt.ylabel("Probability (%)")
    plt.title("Birthday Paradox: Probability Analysis")

    plt.ylim(0, 105)
    plt.legend()
    plt.grid()
    plt.tight_layout()

    plt.savefig("birthday_paradox_graph.png", dpi=150)
    plt.close()

    # ========================================================
    # 10. EXPECTED MATCHING PAIRS GRAPH
    # ========================================================

    plt.figure(figsize=(12, 6))

    plt.plot(
        group_sizes,
        experimental_expected_pairs,
        marker="o",
        markersize=3,
        label="Experimental Expected Pairs"
    )

    plt.plot(
        group_sizes,
        theoretical_expected_pairs,
        linestyle="--",
        label="Theoretical Expected Pairs"
    )

    plt.xlabel("Number of People")
    plt.ylabel("Expected Number of Matching Pairs")

    plt.title("Expected Number of Matching Birthday Pairs")

    plt.legend()
    plt.grid()
    plt.tight_layout()

    plt.savefig("birthday_expected_pairs.png", dpi=150)
    plt.close()

    print("\nBirthday Paradox Analysis Completed!")
    print("=" * 50)
