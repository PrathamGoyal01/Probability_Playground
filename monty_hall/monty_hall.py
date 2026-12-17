
import numpy as np
import matplotlib.pyplot as plt
import csv


# ============================================================
# 1. USER INPUT
# ============================================================

total_simulations = int(
    input("Enter number of simulations: ")
)

if total_simulations <= 0:

    print("Number of simulations must be positive.")

else:

    rng = np.random.default_rng()

    # ========================================================
    # 2. SIMULATE THE GAMES
    # ========================================================

    # Randomly place the car behind one of three doors.
    car_doors = rng.integers(
        0, 3, size=total_simulations
    )

    # Contestant randomly selects a door.
    chosen_doors = rng.integers(
        0, 3, size=total_simulations
    )

    # Identify games where the initial choice is correct.
    initially_correct = (
        chosen_doors == car_doors
    )

    # Host opens a door containing a goat.
    host_doors = np.empty(
        total_simulations, dtype=int
    )

    # If the initial choice is wrong, the host has
    # only one possible goat door to open.
    initially_wrong = ~initially_correct

    host_doors[initially_wrong] = (
        3
        - chosen_doors[initially_wrong]
        - car_doors[initially_wrong]
    )

    # If the initial choice is correct, both other
    # doors contain goats. The host chooses randomly.
    host_doors[initially_correct] = (
        chosen_doors[initially_correct]
        + rng.integers(
            1,
            3,
            size=np.sum(initially_correct)
        )
    ) % 3

    # ========================================================
    # 3. DETERMINE THE DOOR AFTER SWITCHING
    # ========================================================

    # Doors are numbered 0, 1 and 2.
    # Their sum is 3.
    # Removing the chosen and host doors gives
    # the remaining unopened door.

    switched_doors = (
        3 - chosen_doors - host_doors
    )

    # ========================================================
    # 4. CALCULATE WINS
    # ========================================================

    # Strategy 1: Stay with original choice.
    stay_wins = (
        chosen_doors == car_doors
    )

    # Strategy 2: Switch to the other unopened door.
    switch_wins = (
        switched_doors == car_doors
    )

    stay_total_wins = np.sum(stay_wins)
    switch_total_wins = np.sum(switch_wins)

    stay_probability = (
        stay_total_wins / total_simulations
    )

    switch_probability = (
        switch_total_wins / total_simulations
    )

    # ========================================================
    # 5. THEORETICAL PROBABILITIES
    # ========================================================

    theoretical_stay = 1 / 3
    theoretical_switch = 2 / 3

    # ========================================================
    # 6. DISPLAY RESULTS
    # ========================================================

    print("\n" + "=" * 50)
    print("          MONTY HALL SIMULATION")
    print("=" * 50)

    print(f"Total simulations: {total_simulations}")

    print("\nSTAY STRATEGY")
    print("-" * 50)

    print(f"Wins: {stay_total_wins}")

    print(
        f"Experimental probability: "
        f"{stay_probability * 100:.2f}%"
    )

    print(
        f"Theoretical probability: "
        f"{theoretical_stay * 100:.2f}%"
    )

    print("\nSWITCH STRATEGY")
    print("-" * 50)

    print(f"Wins: {switch_total_wins}")

    print(
        f"Experimental probability: "
        f"{switch_probability * 100:.2f}%"
    )

    print(
        f"Theoretical probability: "
        f"{theoretical_switch * 100:.2f}%"
    )

    print("\nADVANTAGE OF SWITCHING")
    print("-" * 50)

    difference = (
        switch_probability - stay_probability
    )

    print(
        f"Experimental advantage: "
        f"{difference * 100:.2f} percentage points"
    )

    print("=" * 50)

    # ========================================================
    # 7. SAVE RESULTS TO CSV
    # ========================================================

    with open(
        "monty_hall_results.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Strategy",
            "Wins",
            "Total Simulations",
            "Experimental Probability (%)",
            "Theoretical Probability (%)"
        ])

        writer.writerow([
            "Stay",
            stay_total_wins,
            total_simulations,
            round(stay_probability * 100, 4),
            round(theoretical_stay * 100, 4)
        ])

        writer.writerow([
            "Switch",
            switch_total_wins,
            total_simulations,
            round(switch_probability * 100, 4),
            round(theoretical_switch * 100, 4)
        ])

    # ========================================================
    # 8. GRAPH: EXPERIMENTAL VS THEORETICAL
    # ========================================================

    strategies = ["Stay", "Switch"]

    experimental = [
        stay_probability * 100,
        switch_probability * 100
    ]

    theoretical = [
        theoretical_stay * 100,
        theoretical_switch * 100
    ]

    x = np.arange(len(strategies))
    width = 0.35

    plt.figure(figsize=(9, 6))

    plt.bar(
        x - width / 2,
        experimental,
        width,
        label="Experimental"
    )

    plt.bar(
        x + width / 2,
        theoretical,
        width,
        label="Theoretical"
    )

    plt.xticks(x, strategies)

    plt.ylabel("Winning Probability (%)")
    plt.xlabel("Strategy")

    plt.title("Monty Hall: Stay vs Switch")

    plt.ylim(0, 100)

    plt.legend()
    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        "monty_hall_comparison.png",
        dpi=150
    )

    plt.close()

    # ========================================================
    # 9. GRAPH: PROBABILITY CONVERGENCE
    # ========================================================

    simulation_numbers = np.arange(
        1,
        total_simulations + 1
    )

    cumulative_stay = (
        np.cumsum(stay_wins)
        / simulation_numbers
        * 100
    )

    cumulative_switch = (
        np.cumsum(switch_wins)
        / simulation_numbers
        * 100
    )

    plt.figure(figsize=(12, 6))

    plt.plot(
        simulation_numbers,
        cumulative_stay,
        label="Stay"
    )

    plt.plot(
        simulation_numbers,
        cumulative_switch,
        label="Switch"
    )

    plt.axhline(
        y=100 / 3,
        linestyle="--",
        label="Stay: Theoretical 33.33%"
    )

    plt.axhline(
        y=200 / 3,
        linestyle=":",
        label="Switch: Theoretical 66.67%"
    )

    plt.xlabel("Number of Simulations")
    plt.ylabel("Cumulative Winning Probability (%)")

    plt.title("Monty Hall: Probability Convergence")

    plt.legend()
    plt.grid(alpha=0.3)

    plt.tight_layout()

    plt.savefig(
        "monty_hall_convergence.png",
        dpi=150
    )

    plt.close()

    # ========================================================
    # 10. FINAL OUTPUT
    # ========================================================

    print("\nFILES GENERATED")
    print("-" * 50)

    print("1. monty_hall_results.csv")
    print("2. monty_hall_comparison.png")
    print("3. monty_hall_convergence.png")

    print("\nMonty Hall Simulation Completed!")
