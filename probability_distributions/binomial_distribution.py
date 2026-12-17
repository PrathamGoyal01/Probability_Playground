
import random
import math
import csv
import matplotlib.pyplot as plt


# ==========================================
# 1. THEORETICAL BINOMIAL PROBABILITY
# ==========================================

def binomial_probability(n, k, p):

    combinations = math.comb(n, k)

    probability = (
        combinations
        * (p ** k)
        * ((1 - p) ** (n - k))
    )

    return probability


# ==========================================
# 2. SIMULATE BINOMIAL EXPERIMENT
# ==========================================

def simulate_binomial(n, p, number_of_simulations):

    results = [0] * (n + 1)

    for i in range(number_of_simulations):

        successes = 0

        for j in range(n):

            if random.random() < p:
                successes += 1

        results[successes] += 1

    return results


# ==========================================
# 3. CALCULATE PROBABILITIES
# ==========================================

def calculate_probabilities(results, number_of_simulations):

    probabilities = []

    for count in results:

        probability = count / number_of_simulations

        probabilities.append(probability)

    return probabilities


# ==========================================
# 4. DISPLAY RESULTS
# ==========================================

def display_results(
    n,
    theoretical_probabilities,
    experimental_probabilities
):

    print("\nBINOMIAL DISTRIBUTION RESULTS")
    print("-" * 65)

    print(
        f"{'Successes':<12}"
        f"{'Theoretical':<20}"
        f"{'Experimental':<20}"
        f"{'Difference':<15}"
    )

    print("-" * 65)

    for k in range(n + 1):

        theoretical = theoretical_probabilities[k]
        experimental = experimental_probabilities[k]

        difference = abs(theoretical - experimental)

        print(
            f"{k:<12}"
            f"{theoretical * 100:<20.4f}"
            f"{experimental * 100:<20.4f}"
            f"{difference * 100:<15.4f}"
        )


# ==========================================
# 5. CREATE DISTRIBUTION GRAPH
# ==========================================

def distribution_graph(
    n,
    theoretical_probabilities,
    experimental_probabilities
):

    outcomes = list(range(n + 1))

    width = 0.35

    plt.figure(figsize=(10, 6))

    plt.bar(
        [x - width / 2 for x in outcomes],
        theoretical_probabilities,
        width,
        label="Theoretical"
    )

    plt.bar(
        [x + width / 2 for x in outcomes],
        experimental_probabilities,
        width,
        label="Experimental"
    )

    plt.xlabel("Number of Successes")
    plt.ylabel("Probability")

    plt.title("Binomial Distribution")

    plt.xticks(outcomes)

    plt.legend()
    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    plt.savefig("binomial_distribution.png", dpi=150)

    plt.close()


# ==========================================
# 6. CONVERGENCE GRAPH
# ==========================================

def convergence_graph(
    n,
    p,
    number_of_simulations,
    theoretical_probabilities
):

    counts = [0] * (n + 1)

    simulation_numbers = []
    experimental_values = []

    for i in range(number_of_simulations):

        successes = 0

        for j in range(n):

            if random.random() < p:
                successes += 1

        counts[successes] += 1

        if (i + 1) % 100 == 0:

            experimental_probability = (
                counts[2] / (i + 1)
                if n >= 2 else counts[1] / (i + 1)
            )

            simulation_numbers.append(i + 1)
            experimental_values.append(experimental_probability)

    # Choose the most useful outcome to track:
    # the number of successes closest to the expected value.
    target = round(n * p)

    target_probabilities = [
        count / number_of_simulations
        for count in counts
    ]

    plt.figure(figsize=(10, 6))

    plt.plot(
        simulation_numbers,
        [
            sum(1 for _ in []) + counts[0] * 0
            for _ in simulation_numbers
        ],
        alpha=0
    )

    # Calculate the running probability for the target outcome.
    # Re-run the experiment with checkpoints for a clean convergence graph.
    counts = [0] * (n + 1)
    running_probabilities = []

    for i in range(number_of_simulations):

        successes = 0

        for j in range(n):

            if random.random() < p:
                successes += 1

        counts[successes] += 1

        if (i + 1) % 100 == 0:
            running_probabilities.append(
                counts[target] / (i + 1)
            )

    plt.plot(
        list(range(100, number_of_simulations + 1, 100)),
        running_probabilities,
        label="Experimental Probability"
    )

    plt.axhline(
        y=theoretical_probabilities[target],
        linestyle="--",
        label="Theoretical Probability"
    )

    plt.xlabel("Number of Simulations")
    plt.ylabel(f"P(X = {target})")

    plt.title(
        f"Convergence of Probability for {target} Successes"
    )

    plt.legend()
    plt.grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig("binomial_convergence.png", dpi=150)

    plt.close()


# ==========================================
# 7. SAVE RESULTS TO CSV
# ==========================================

def save_results(
    n,
    theoretical_probabilities,
    experimental_probabilities
):

    with open(
        "binomial_results.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Number of Successes",
            "Theoretical Probability",
            "Experimental Probability",
            "Difference"
        ])

        for k in range(n + 1):

            theoretical = theoretical_probabilities[k]
            experimental = experimental_probabilities[k]

            writer.writerow([
                k,
                theoretical,
                experimental,
                abs(theoretical - experimental)
            ])


# ==========================================
# 8. MAIN PROGRAM
# ==========================================

def main():

    print("=" * 55)
    print("BINOMIAL DISTRIBUTION SIMULATOR")
    print("=" * 55)

    try:

        n = int(input("\nEnter number of trials: "))

        p = float(input("Enter probability of success (0 to 1): "))

        number_of_simulations = int(
            input("Enter number of simulations: ")
        )

        if n <= 0:
            print("Number of trials must be positive.")
            return

        if p < 0 or p > 1:
            print("Probability must be between 0 and 1.")
            return

        if number_of_simulations <= 0:
            print("Number of simulations must be positive.")
            return

    except ValueError:

        print("Please enter valid numerical values.")
        return

    # Calculate theoretical probabilities

    theoretical_probabilities = []

    for k in range(n + 1):

        probability = binomial_probability(n, k, p)

        theoretical_probabilities.append(probability)

    # Run simulations

    print("\nRunning simulations...")

    results = simulate_binomial(
        n,
        p,
        number_of_simulations
    )

    experimental_probabilities = calculate_probabilities(
        results,
        number_of_simulations
    )

    # Display results

    display_results(
        n,
        theoretical_probabilities,
        experimental_probabilities
    )

    # Generate graphs

    distribution_graph(
        n,
        theoretical_probabilities,
        experimental_probabilities
    )

    convergence_graph(
        n,
        p,
        number_of_simulations,
        theoretical_probabilities
    )

    # Save CSV

    save_results(
        n,
        theoretical_probabilities,
        experimental_probabilities
    )

    # Display important mathematical values

    expected_value = n * p
    variance = n * p * (1 - p)

    print("\nMATHEMATICAL PROPERTIES")
    print("-" * 35)

    print(f"Expected Value: {expected_value:.4f}")
    print(f"Variance:      {variance:.4f}")
    print(f"Standard Deviation: {math.sqrt(variance):.4f}")

    print("\nGenerated files:")
    print("1. binomial_distribution.png")
    print("2. binomial_convergence.png")
    print("3. binomial_results.csv")

    print("\nSimulation completed!")


if __name__ == "__main__":
    main()
