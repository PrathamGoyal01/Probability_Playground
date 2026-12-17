
import random
import matplotlib.pyplot as plt


# 1. Get user input
total_rolls = int(input("Enter the number of two-dice rolls: "))

if total_rolls <= 0:
    print("Please enter a positive number of rolls.")

else:

    # 2. Initialize variables
    frequency = [0] * 11

    theoretical_frequencies = [
        1, 2, 3, 4, 5, 6, 5, 4, 3, 2, 1
    ]

    # Event counters
    greater_than_8 = 0
    even_sum = 0
    doubles = 0
    sum_equal_7 = 0

    # Theoretical event probabilities
    theoretical_events = {
        "Sum greater than 8": 10 / 36,
        "Even sum": 18 / 36,
        "Doubles": 6 / 36,
        "Sum equal to 7": 6 / 36
    }

    # 3. Simulate two dice
    for _ in range(total_rolls):

        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)

        total = die1 + die2

        # Count frequency of each sum
        frequency[total - 2] += 1

        # Count event occurrences
        if total > 8:
            greater_than_8 += 1

        if total % 2 == 0:
            even_sum += 1

        if die1 == die2:
            doubles += 1

        if total == 7:
            sum_equal_7 += 1

    # 4. Calculate distribution probabilities
    theoretical_probabilities = [
        count / 36 for count in theoretical_frequencies
    ]

    experimental_probabilities = [
        count / total_rolls for count in frequency
    ]

    # 5. Display distribution results
    print("\n" + "=" * 85)
    print("                         TWO DICE SIMULATION")
    print("=" * 85)

    print(
        f"{'Sum':<10}"
        f"{'Frequency':<15}"
        f"{'Experimental':<20}"
        f"{'Theoretical':<15}"
        f"{'Difference'}"
    )

    for i in range(11):

        difference = abs(
            experimental_probabilities[i]
            - theoretical_probabilities[i]
        )

        print(
            f"{i + 2:<10}"
            f"{frequency[i]:<15}"
            f"{experimental_probabilities[i] * 100:<20.2f}"
            f"{theoretical_probabilities[i] * 100:<15.2f}"
            f"{difference * 100:.2f}%"
        )

    print("=" * 85)

    # 6. Event-based probability comparison
    print("\nEVENT-BASED PROBABILITY COMPARISON")
    print("-" * 85)

    event_results = {
        "Sum greater than 8": greater_than_8 / total_rolls,
        "Even sum": even_sum / total_rolls,
        "Doubles": doubles / total_rolls,
        "Sum equal to 7": sum_equal_7 / total_rolls
    }

    print(
        f"{'Event':<25}"
        f"{'Experimental':<22}"
        f"{'Theoretical':<20}"
        f"{'Difference'}"
    )

    for event in event_results:

        experimental = event_results[event]
        theoretical = theoretical_events[event]

        difference = abs(experimental - theoretical)

        print(
            f"{event:<25}"
            f"{experimental * 100:<22.2f}"
            f"{theoretical * 100:<20.2f}"
            f"{difference * 100:.2f}%"
        )

    print("-" * 85)

    # 7. Prepare graph data
    sums = list(range(2, 13))

    experimental_percentages = [
        probability * 100
        for probability in experimental_probabilities
    ]

    theoretical_percentages = [
        probability * 100
        for probability in theoretical_probabilities
    ]

    # 8. Plot probability distribution
    plt.figure(figsize=(10, 6))

    plt.bar(
        sums,
        experimental_percentages,
        width=0.4,
        label="Experimental Probability"
    )

    plt.plot(
        sums,
        theoretical_percentages,
        marker="o",
        linestyle="--",
        label="Theoretical Probability"
    )

    plt.xlabel("Sum of Two Dice")
    plt.ylabel("Probability (%)")
    plt.title("Two Dice Probability Distribution")

    plt.xticks(sums)
    plt.legend()
    plt.grid(axis="y")

    plt.tight_layout()
    plt.savefig("two_dice_distribution.png", dpi=150)

    print("\nGraph saved as two_dice_distribution.png")
