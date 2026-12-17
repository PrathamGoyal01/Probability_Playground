
import random
import csv
import matplotlib.pyplot as plt


# ==========================================
# 1. CONDITIONAL PROBABILITY USING TWO DICE
# ==========================================

def dice_simulation(number_of_simulations):

    sum_is_eight = 0
    first_die_even = 0
    both_events = 0

    simulation_numbers = []
    probabilities = []

    for i in range(number_of_simulations):

        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)

        event_a = (die1 + die2 == 8)
        event_b = (die1 % 2 == 0)

        if event_a:
            sum_is_eight += 1

        if event_b:
            first_die_even += 1

        if event_a and event_b:
            both_events += 1

        if (i + 1) % 100 == 0:

            if first_die_even > 0:
                probability = both_events / first_die_even

                simulation_numbers.append(i + 1)
                probabilities.append(probability)

    experimental = {
        "P(A)": sum_is_eight / number_of_simulations,
        "P(B)": first_die_even / number_of_simulations,
        "P(A and B)": both_events / number_of_simulations,
        "P(A | B)": (
            both_events / first_die_even
            if first_die_even > 0 else 0
        )
    }

    theoretical = {
        "P(A)": 5 / 36,
        "P(B)": 1 / 2,
        "P(A and B)": 3 / 36,
        "P(A | B)": 1 / 6
    }

    return experimental, theoretical, simulation_numbers, probabilities


# ==========================================
# 2. BAYES' THEOREM SIMULATION
# ==========================================

def bayes_simulation(number_of_simulations):

    # Hypothetical test assumptions
    prevalence = 0.01
    sensitivity = 0.95
    specificity = 0.90

    people_with_condition = 0
    positive_results = 0
    true_positives = 0
    false_positives = 0

    simulation_numbers = []
    probabilities = []

    for i in range(number_of_simulations):

        has_condition = random.random() < prevalence

        if has_condition:
            people_with_condition += 1

            test_positive = random.random() < sensitivity

        else:
            test_positive = random.random() < (1 - specificity)

        if test_positive:

            positive_results += 1

            if has_condition:
                true_positives += 1
            else:
                false_positives += 1

        if (i + 1) % 100 == 0:

            if positive_results > 0:

                probability = true_positives / positive_results

                simulation_numbers.append(i + 1)
                probabilities.append(probability)

    probability_positive = (
        prevalence * sensitivity
        + (1 - prevalence) * (1 - specificity)
    )

    theoretical_probability = (
        prevalence * sensitivity / probability_positive
    )

    experimental_probability = (
        true_positives / positive_results
        if positive_results > 0 else 0
    )

    experimental = {
        "Positive results": positive_results,
        "True positives": true_positives,
        "False positives": false_positives,
        "P(Condition | Positive)": experimental_probability
    }

    theoretical = {
        "P(Positive)": probability_positive,
        "P(Condition | Positive)": theoretical_probability
    }

    return (
        experimental,
        theoretical,
        simulation_numbers,
        probabilities
    )


# ==========================================
# 3. DISPLAY DICE RESULTS
# ==========================================

def display_dice_results(experimental, theoretical):

    print("\nCONDITIONAL PROBABILITY RESULTS")
    print("--------------------------------")

    for event in theoretical:

        exp_value = experimental[event]
        theo_value = theoretical[event]

        print(f"\n{event}")
        print(f"Experimental: {exp_value * 100:.4f}%")
        print(f"Theoretical:  {theo_value * 100:.4f}%")

        difference = abs(exp_value - theo_value)

        print(f"Difference:   {difference * 100:.4f}%")


# ==========================================
# 4. DISPLAY BAYES RESULTS
# ==========================================

def display_bayes_results(experimental, theoretical):

    print("\nBAYES' THEOREM RESULTS")
    print("----------------------")

    print("\nNumber of positive results:",
          experimental["Positive results"])

    print("Number of true positives:",
          experimental["True positives"])

    print("Number of false positives:",
          experimental["False positives"])

    exp_value = experimental["P(Condition | Positive)"]
    theo_value = theoretical["P(Condition | Positive)"]

    print("\nProbability of having the condition given a positive result:")

    print(f"Experimental: {exp_value * 100:.4f}%")
    print(f"Theoretical:  {theo_value * 100:.4f}%")

    print(f"Difference:   {abs(exp_value - theo_value) * 100:.4f}%")


# ==========================================
# 5. DICE COMPARISON GRAPH
# ==========================================

def dice_comparison_graph(experimental, theoretical):

    events = list(theoretical.keys())

    experimental_values = [
        experimental[event] * 100
        for event in events
    ]

    theoretical_values = [
        theoretical[event] * 100
        for event in events
    ]

    x = range(len(events))
    width = 0.35

    plt.figure(figsize=(10, 6))

    plt.bar(
        [i - width / 2 for i in x],
        experimental_values,
        width,
        label="Experimental"
    )

    plt.bar(
        [i + width / 2 for i in x],
        theoretical_values,
        width,
        label="Theoretical"
    )

    plt.xticks(list(x), events)

    plt.xlabel("Events")
    plt.ylabel("Probability (%)")
    plt.title("Conditional Probability Using Two Dice")

    plt.legend()
    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig("dice_probability_comparison.png", dpi=150)
    plt.close()


# ==========================================
# 6. DICE CONVERGENCE GRAPH
# ==========================================

def dice_convergence_graph(simulation_numbers, probabilities):

    plt.figure(figsize=(10, 6))

    plt.plot(
        simulation_numbers,
        [p * 100 for p in probabilities],
        label="Experimental Probability"
    )

    plt.axhline(
        y=(1 / 6) * 100,
        linestyle="--",
        label="Theoretical Probability"
    )

    plt.xlabel("Number of Simulations")
    plt.ylabel("P(A | B) (%)")
    plt.title("Conditional Probability Convergence")

    plt.legend()
    plt.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig("dice_probability_convergence.png", dpi=150)
    plt.close()


# ==========================================
# 7. BAYES COMPARISON GRAPH
# ==========================================

def bayes_comparison_graph(experimental, theoretical):

    values = [
        experimental["P(Condition | Positive)"] * 100,
        theoretical["P(Condition | Positive)"] * 100
    ]

    labels = ["Experimental", "Theoretical"]

    plt.figure(figsize=(8, 6))

    plt.bar(labels, values)

    plt.ylabel("Probability (%)")
    plt.title("Bayes' Theorem Probability Comparison")

    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig("bayes_probability_comparison.png", dpi=150)
    plt.close()


# ==========================================
# 8. BAYES CONVERGENCE GRAPH
# ==========================================

def bayes_convergence_graph(
    simulation_numbers,
    probabilities,
    theoretical_probability
):

    plt.figure(figsize=(10, 6))

    plt.plot(
        simulation_numbers,
        [p * 100 for p in probabilities],
        label="Experimental Probability"
    )

    plt.axhline(
        y=theoretical_probability * 100,
        linestyle="--",
        label="Theoretical Probability"
    )

    plt.xlabel("Number of Simulations")
    plt.ylabel("P(Condition | Positive) (%)")
    plt.title("Bayes' Theorem Convergence")

    plt.legend()
    plt.grid(alpha=0.3)

    plt.tight_layout()
    plt.savefig("bayes_probability_convergence.png", dpi=150)
    plt.close()


# ==========================================
# 9. SAVE RESULTS TO CSV
# ==========================================

def save_results(
    dice_experimental,
    dice_theoretical,
    bayes_experimental,
    bayes_theoretical
):

    with open(
        "conditional_probability_results.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Experiment",
            "Event",
            "Experimental Probability",
            "Theoretical Probability",
            "Difference"
        ])

        for event in dice_theoretical:

            exp_value = dice_experimental[event]
            theo_value = dice_theoretical[event]

            writer.writerow([
                "Two Dice",
                event,
                exp_value,
                theo_value,
                abs(exp_value - theo_value)
            ])

        exp_value = bayes_experimental["P(Condition | Positive)"]
        theo_value = bayes_theoretical["P(Condition | Positive)"]

        writer.writerow([
            "Bayes Theorem",
            "P(Condition | Positive)",
            exp_value,
            theo_value,
            abs(exp_value - theo_value)
        ])


# ==========================================
# 10. MAIN PROGRAM
# ==========================================

def main():

    print("=" * 55)
    print("CONDITIONAL PROBABILITY AND BAYES' THEOREM")
    print("=" * 55)

    try:
        number_of_simulations = int(
            input("\nEnter number of simulations: ")
        )

        if number_of_simulations <= 0:
            print("Please enter a positive number.")
            return

    except ValueError:
        print("Invalid input. Please enter an integer.")
        return

    print("\nRunning simulations...")

    # Run the dice experiment
    (
        dice_experimental,
        dice_theoretical,
        dice_numbers,
        dice_probabilities
    ) = dice_simulation(number_of_simulations)

    # Run the Bayes experiment
    (
        bayes_experimental,
        bayes_theoretical,
        bayes_numbers,
        bayes_probabilities
    ) = bayes_simulation(number_of_simulations)

    # Display results
    display_dice_results(
        dice_experimental,
        dice_theoretical
    )

    display_bayes_results(
        bayes_experimental,
        bayes_theoretical
    )

    # Create graphs
    dice_comparison_graph(
        dice_experimental,
        dice_theoretical
    )

    dice_convergence_graph(
        dice_numbers,
        dice_probabilities
    )

    bayes_comparison_graph(
        bayes_experimental,
        bayes_theoretical
    )

    bayes_convergence_graph(
        bayes_numbers,
        bayes_probabilities,
        bayes_theoretical["P(Condition | Positive)"]
    )

    # Save results
    save_results(
        dice_experimental,
        dice_theoretical,
        bayes_experimental,
        bayes_theoretical
    )

    print("\n" + "=" * 55)
    print("SIMULATION COMPLETED!")
    print("=" * 55)

    print("\nGenerated files:")
    print("1. conditional_probability_results.csv")
    print("2. dice_probability_comparison.png")
    print("3. dice_probability_convergence.png")
    print("4. bayes_probability_comparison.png")
    print("5. bayes_probability_convergence.png")


if __name__ == "__main__":
    main()
