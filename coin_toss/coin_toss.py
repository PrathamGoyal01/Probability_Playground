
import random
import matplotlib.pyplot as plt


# 1. Function to run one coin toss simulation
def run_simulation(total_tosses, probability_heads):

    heads = 0
    probabilities = []

    for i in range(total_tosses):

        number = random.random()

        if number < probability_heads:
            heads += 1

        # Calculate cumulative probability of Heads
        probability = (heads / (i + 1)) * 100
        probabilities.append(probability)

    heads_probability = (heads / total_tosses) * 100

    return heads_probability, probabilities


# 2. Get user input
probability_heads = float(input("Enter probability of Heads (%): "))
probability_tails = float(input("Enter probability of Tails (%): "))


# 3. Validate probabilities
if (probability_heads < 0 or probability_tails < 0
        or probability_heads > 100 or probability_tails > 100
        or abs(probability_heads + probability_tails - 100) > 0.000001):

    print("Invalid probabilities. Their sum must be 100%.")

else:

    # Convert Heads probability into decimal
    probability_heads = probability_heads / 100

    total_tosses = int(input("Enter number of tosses per simulation: "))
    number_of_simulations = int(input("Enter number of simulations: "))

    if total_tosses <= 0 or number_of_simulations <= 0:

        print("Please enter positive numbers.")

    else:

        # 4. Initialize variables
        simulation_results = []
        first_run_probabilities = []

        # 5. Run multiple simulations
        for i in range(number_of_simulations):

            result, probabilities = run_simulation(
                total_tosses, probability_heads
            )

            simulation_results.append(result)

            # Keep cumulative probabilities from the first run
            if i == 0:
                first_run_probabilities = probabilities

            print(f"Simulation {i + 1}: {result:.2f}%")

        # 6. Calculate average probability
        average_probability = (
            sum(simulation_results) / number_of_simulations
        )

        # 7. Display results
        print("\n" + "=" * 40)
        print("       COIN TOSS SIMULATION")
        print("=" * 40)

        print(f"Total tosses per simulation : {total_tosses}")
        print(f"Number of simulations       : {number_of_simulations}")

        print("\nTheoretical Probability")
        print(f"Heads : {probability_heads * 100:.2f}%")
        print(f"Tails : {(1 - probability_heads) * 100:.2f}%")

        print("\nResults")
        print(f"Average Heads Probability : {average_probability:.2f}%")

        print("=" * 40)

        # 8. Create Law of Large Numbers graph
        toss_numbers = range(1, total_tosses + 1)

        plt.figure(figsize=(10, 6))

        plt.plot(
            toss_numbers,
            first_run_probabilities,
            label="Experimental Probability"
        )

        plt.axhline(
            y=probability_heads * 100,
            color="red",
            linestyle="--",
            label="Theoretical Probability"
        )

        plt.xlabel("Number of Tosses")
        plt.ylabel("Probability of Heads (%)")
        plt.title("Law of Large Numbers - Coin Toss Simulation")

        plt.legend()
        plt.grid()

        plt.tight_layout()
        plt.savefig("coin_toss_graph.png", dpi=150)

        print("\nGraph saved as coin_toss_graph.png")


        plt.figure(figsize=(10, 6))

        simulation_numbers = range(1, number_of_simulations + 1)

        plt.bar(simulation_numbers, simulation_results)

        plt.axhline(
            y=probability_heads * 100,
            color="red",
            linestyle="--",
            label="Theoretical Probability"
        )

        plt.xlabel("Simulation Number")
        plt.ylabel("Experimental Probability of Heads (%)")
        plt.title("Comparison of Multiple Simulations")

        plt.legend()
        plt.grid(axis="y")

        plt.tight_layout()
        plt.savefig("simulation_comparison.png", dpi=150)
