
import random
import matplotlib.pyplot as plt


# 1. Get user input
total_rolls = int(input("Enter the number of dice rolls: "))

if total_rolls <= 0:
    print("Please enter a positive number of rolls.")

else:

    # 2. Initialize variables
    frequency = [0] * 6
    cumulative_probabilities = [[] for _ in range(6)]

    # 3. Run dice simulation
    for i in range(total_rolls):

        result = random.randint(1, 6)

        frequency[result - 1] += 1

        # Calculate cumulative probability for each face
        for j in range(6):
            probability = (frequency[j] / (i + 1)) * 100
            cumulative_probabilities[j].append(probability)

    # 4. Calculate theoretical probability
    theoretical_probability = 1 / 6

    # 5. Display results
    print("\n" + "=" * 75)
    print("                         DICE SIMULATION")
    print("=" * 75)

    print(f"Total rolls: {total_rolls}\n")

    print(
        f"{'Face':<10}"
        f"{'Frequency':<12}"
        f"{'Experimental':<17}"
        f"{'Theoretical':<15}"
        f"{'Difference'}"
    )

    for i in range(6):

        experimental_probability = frequency[i] / total_rolls

        difference = abs(
            experimental_probability - theoretical_probability
        )

        print(
            f"{i + 1:<10}"
            f"{frequency[i]:<12}"
            f"{experimental_probability * 100:<17.2f}"
            f"{theoretical_probability * 100:<15.2f}"
            f"{difference * 100:.2f}%"
        )

    print("=" * 75)

    # 6. Frequency distribution graph
    faces = [1, 2, 3, 4, 5, 6]

    plt.figure(figsize=(8, 5))

    plt.bar(faces, frequency)

    plt.xlabel("Dice Face")
    plt.ylabel("Frequency")
    plt.title("Dice Roll Frequency Distribution")

    plt.xticks(faces)
    plt.grid(axis="y")

    plt.tight_layout()
    plt.savefig("dice_frequency.png", dpi=150)

    # 7. Experimental vs theoretical probability graph
    experimental_probabilities = [
        (count / total_rolls) * 100 for count in frequency
    ]

    plt.figure(figsize=(9, 5))

    plt.bar(
        faces,
        experimental_probabilities,
        width=0.4,
        label="Experimental Probability"
    )

    plt.axhline(
        y=100 / 6,
        color="red",
        linestyle="--",
        label="Theoretical Probability"
    )

    plt.xlabel("Dice Face")
    plt.ylabel("Probability (%)")
    plt.title("Experimental vs Theoretical Probability")

    plt.xticks(faces)
    plt.legend()
    plt.grid(axis="y")

    plt.tight_layout()
    plt.savefig("dice_probability_comparison.png", dpi=150)

    # 8. Law of Large Numbers graph
    roll_numbers = range(1, total_rolls + 1)

    plt.figure(figsize=(12, 6))

    for i in range(6):
        plt.plot(
            roll_numbers,
            cumulative_probabilities[i],
            label=f"Face {i + 1}"
        )

    plt.axhline(
        y=100 / 6,
        color="black",
        linestyle="--",
        label="Theoretical Probability"
    )

    plt.xlabel("Number of Rolls")
    plt.ylabel("Cumulative Probability (%)")
    plt.title("Law of Large Numbers - Dice Simulation")

    plt.legend()
    plt.grid()

    plt.tight_layout()
    plt.savefig("dice_lln.png", dpi=150)

    print("\nGraphs saved successfully:")
    print("1. dice_frequency.png")
    print("2. dice_probability_comparison.png")
    print("3. dice_lln.png")
