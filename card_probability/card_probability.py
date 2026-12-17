
import random
import csv
import matplotlib.pyplot as plt
from collections import Counter


# ==================================================
# 1. DECK CREATION
# ==================================================

SUITS = ["Hearts", "Diamonds", "Clubs", "Spades"]

RANKS = [
    "Ace", "2", "3", "4", "5", "6", "7",
    "8", "9", "10", "Jack", "Queen", "King"
]

RANK_VALUES = {
    "2": 2, "3": 3, "4": 4, "5": 5,
    "6": 6, "7": 7, "8": 8, "9": 9,
    "10": 10, "Jack": 11, "Queen": 12,
    "King": 13, "Ace": 14
}

RED_SUITS = ["Hearts", "Diamonds"]

DECK = [
    (rank, suit)
    for suit in SUITS
    for rank in RANKS
]


# ==================================================
# 2. SINGLE-CARD SIMULATION
# ==================================================

def single_card_simulation(number_of_simulations):

    results = {
        "Ace": 0,
        "King": 0,
        "Heart": 0
    }

    theoretical = {
        "Ace": 4 / 52,
        "King": 4 / 52,
        "Heart": 13 / 52
    }

    for _ in range(number_of_simulations):

        card = random.choice(DECK)

        rank, suit = card

        if rank == "Ace":
            results["Ace"] += 1

        if rank == "King":
            results["King"] += 1

        if suit == "Hearts":
            results["Heart"] += 1

    return results, theoretical


# ==================================================
# 3. TWO-CARD SIMULATION
# ==================================================

def two_card_simulation(number_of_simulations):

    results = {
        "Two Aces": 0,
        "Same Suit": 0,
        "At Least One Ace": 0,
        "Two Red Cards": 0
    }

    theoretical = {
        "Two Aces": (4 / 52) * (3 / 51),

        "Same Suit": 12 / 51,

        "At Least One Ace":
            1 - (48 / 52) * (47 / 51),

        "Two Red Cards":
            (26 / 52) * (25 / 51)
    }

    for _ in range(number_of_simulations):

        # Draw two different cards
        card1, card2 = random.sample(DECK, 2)

        rank1, suit1 = card1
        rank2, suit2 = card2

        if rank1 == "Ace" and rank2 == "Ace":
            results["Two Aces"] += 1

        if suit1 == suit2:
            results["Same Suit"] += 1

        if rank1 == "Ace" or rank2 == "Ace":
            results["At Least One Ace"] += 1

        if suit1 in RED_SUITS and suit2 in RED_SUITS:
            results["Two Red Cards"] += 1

    return results, theoretical


# ==================================================
# 4. FIVE-CARD HAND CLASSIFICATION
# ==================================================

def classify_hand(hand):

    values = sorted(
        [RANK_VALUES[rank] for rank, suit in hand]
    )

    suits = [suit for rank, suit in hand]

    counts = Counter(values)

    frequencies = sorted(
        counts.values(),
        reverse=True
    )

    # Check whether all cards have the same suit
    is_flush = len(set(suits)) == 1

    # Check for a straight
    unique_values = sorted(set(values))

    is_straight = False
    straight_high = None

    if len(unique_values) == 5:

        if unique_values == [2, 3, 4, 5, 14]:
            # Ace can also act as 1
            is_straight = True
            straight_high = 5

        elif unique_values[-1] - unique_values[0] == 4:
            is_straight = True
            straight_high = unique_values[-1]

    # Straight flush and royal flush
    if is_straight and is_flush:

        if straight_high == 14:
            return "Royal Flush"

        return "Straight Flush"

    # Four cards of the same rank
    if frequencies == [4, 1]:
        return "Four of a Kind"

    # Three cards of one rank and two of another
    if frequencies == [3, 2]:
        return "Full House"

    if is_flush:
        return "Flush"

    if is_straight:
        return "Straight"

    if frequencies == [3, 1, 1]:
        return "Three of a Kind"

    if frequencies == [2, 2, 1]:
        return "Two Pair"

    if frequencies == [2, 1, 1, 1]:
        return "One Pair"

    return "High Card"


# ==================================================
# 5. FIVE-CARD POKER SIMULATION
# ==================================================

POKER_CATEGORIES = [
    "Royal Flush",
    "Straight Flush",
    "Four of a Kind",
    "Full House",
    "Flush",
    "Straight",
    "Three of a Kind",
    "Two Pair",
    "One Pair",
    "High Card"
]

# Exact number of possible five-card hands
# in each category.

TOTAL_HANDS = 2598960

POKER_THEORETICAL_COUNTS = {
    "Royal Flush": 4,
    "Straight Flush": 36,
    "Four of a Kind": 624,
    "Full House": 3744,
    "Flush": 5108,
    "Straight": 10200,
    "Three of a Kind": 54912,
    "Two Pair": 123552,
    "One Pair": 1098240,
    "High Card": 1302540
}


def five_card_simulation(number_of_simulations):

    results = {
        category: 0
        for category in POKER_CATEGORIES
    }

    theoretical = {
        category: count / TOTAL_HANDS
        for category, count
        in POKER_THEORETICAL_COUNTS.items()
    }

    for _ in range(number_of_simulations):

        # Draw five cards without replacement
        hand = random.sample(DECK, 5)

        category = classify_hand(hand)

        results[category] += 1

    return results, theoretical


# ==================================================
# 6. DISPLAY RESULTS
# ==================================================

def display_results(title, results, theoretical,
                    number_of_simulations):

    print("\n" + "=" * 65)
    print(title.upper())
    print("=" * 65)

    for event, count in results.items():

        experimental = count / number_of_simulations
        expected = theoretical[event]

        difference = abs(experimental - expected)

        print(f"\n{event}")
        print(f"Occurrences: {count}")

        print(
            f"Experimental probability: "
            f"{experimental * 100:.4f}%"
        )

        print(
            f"Theoretical probability: "
            f"{expected * 100:.4f}%"
        )

        print(
            f"Difference: "
            f"{difference * 100:.4f}%"
        )


# ==================================================
# 7. SAVE RESULTS TO CSV
# ==================================================

def save_results(all_results, number_of_simulations):

    with open(
        "card_probability_results.csv",
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Experiment",
            "Event",
            "Occurrences",
            "Experimental Probability (%)",
            "Theoretical Probability (%)",
            "Difference (%)"
        ])

        for experiment, results, theoretical in all_results:

            for event, count in results.items():

                experimental = count / number_of_simulations
                expected = theoretical[event]

                writer.writerow([
                    experiment,
                    event,
                    count,
                    round(experimental * 100, 4),
                    round(expected * 100, 4),
                    round(abs(experimental - expected) * 100, 4)
                ])


# ==================================================
# 8. CREATE GRAPHS
# ==================================================

def create_graph(results, theoretical,
                 number_of_simulations,
                 title, filename):

    events = list(results.keys())

    experimental_values = [
        results[event] / number_of_simulations * 100
        for event in events
    ]

    theoretical_values = [
        theoretical[event] * 100
        for event in events
    ]

    x = range(len(events))
    width = 0.35

    plt.figure(figsize=(12, 6))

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

    plt.xticks(
        list(x),
        events,
        rotation=30,
        ha="right"
    )

    plt.ylabel("Probability (%)")
    plt.title(title)
    plt.legend()
    plt.grid(axis="y", alpha=0.3)

    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.close()


# ==================================================
# 9. MAIN PROGRAM
# ==================================================

def main():

    print("=" * 55)
    print("CARD PROBABILITY SIMULATION")
    print("=" * 55)

    print("\nA standard deck contains 52 cards.")

    try:
        number_of_simulations = int(
            input("\nEnter number of simulations: ")
        )

        if number_of_simulations <= 0:
            print("Please enter a positive number.")
            return

    except ValueError:
        print("Please enter a valid integer.")
        return

    print("\nRunning simulations...")

    # Single-card experiment
    single_results, single_theoretical = (
        single_card_simulation(number_of_simulations)
    )

    # Two-card experiment
    two_results, two_theoretical = (
        two_card_simulation(number_of_simulations)
    )

    # Five-card poker experiment
    poker_results, poker_theoretical = (
        five_card_simulation(number_of_simulations)
    )

    # Display all results
    display_results(
        "Single Card Simulation",
        single_results,
        single_theoretical,
        number_of_simulations
    )

    display_results(
        "Two Card Simulation",
        two_results,
        two_theoretical,
        number_of_simulations
    )

    display_results(
        "Five Card Poker Simulation",
        poker_results,
        poker_theoretical,
        number_of_simulations
    )

    # Save CSV
    all_results = [
        ("Single Card", single_results, single_theoretical),
        ("Two Cards", two_results, two_theoretical),
        ("Five Cards", poker_results, poker_theoretical)
    ]

    save_results(
        all_results,
        number_of_simulations
    )

    # Save graphs
    create_graph(
        single_results,
        single_theoretical,
        number_of_simulations,
        "Single Card Probability",
        "single_card_probability.png"
    )

    create_graph(
        two_results,
        two_theoretical,
        number_of_simulations,
        "Two Card Probability",
        "two_card_probability.png"
    )

    create_graph(
        poker_results,
        poker_theoretical,
        number_of_simulations,
        "Five Card Poker Hand Distribution",
        "poker_hand_distribution.png"
    )

    print("\n" + "=" * 55)
    print("CARD PROBABILITY SIMULATION COMPLETED!")
    print("=" * 55)

    print("\nFiles generated:")
    print("1. card_probability_results.csv")
    print("2. single_card_probability.png")
    print("3. two_card_probability.png")
    print("4. poker_hand_distribution.png")


if __name__ == "__main__":
    main()
