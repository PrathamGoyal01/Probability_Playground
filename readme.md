# Probability Playground

**Probability Playground** is a Python-based project that explores probability and statistical concepts through simulations, mathematical calculations, and visualizations.

The main objective of this project is to understand how theoretical probability works and how closely experimental results approach theoretical values when experiments are repeated many times.

## 1. Project Motivation

I started this project to strengthen my understanding of probability by connecting mathematical theory with programming.

Instead of limiting myself to solving probability problems using formulas, I wanted to simulate different experiments, observe their outcomes, analyze the results, and understand why certain mathematical principles work.

I developed the project incrementally, starting with basic probability experiments and gradually moving towards more complex problems.

## 2. Concepts and Experiments

The project currently covers the following topics:

### Basic Probability
- Coin toss simulations (fair and biased coins).
- Single-die and two-dice simulations.
- Theoretical vs experimental probability.
- Event-based probability calculations.
- Frequency distributions.

### Birthday Paradox
- Probability of at least one shared birthday.
- Complementary probability.
- Exactly one matching pair.
- Expected number of matching pairs.
- Comparison of theoretical and simulated results.

### Monty Hall Problem
- Probability of winning by staying or switching.
- Conditional probability.
- Simulation of the Monty Hall game.
- Understanding why switching gives a 2/3 probability of winning.

### Card Probability
- Single-card probability.
- Two-card probability without replacement.
- Combinatorial calculations.
- Poker hand classification.
- Theoretical poker hand distributions.

### Conditional Probability and Bayes' Theorem
- Conditional probability using two dice.
- Joint probability.
- Bayes' theorem.
- Prevalence, sensitivity, and specificity.
- False-positive probability.
- Experimental vs theoretical posterior probability.

## 3. My Approach and Learning Process

I approached this project as a learning exercise rather than simply writing programs to produce numerical answers.

For each experiment, I focused on:

1. Understanding the underlying mathematical concept.
2. Identifying the theoretical probability.
3. Understanding the logic required to simulate the experiment.
4. Implementing the simulation in Python.
5. Running repeated experiments and collecting results.
6. Comparing experimental results with theoretical calculations.
7. Generating graphs to visualize the outcomes.
8. Reviewing the results and improving the implementation.

Through this process, I explored probability, combinatorics, conditional probability, Monte Carlo simulations, and statistical reasoning.

## 4. Use of AI Assistance

I used ChatGPT as a learning and coding assistant throughout the development of this project.

My work involved choosing the project idea, deciding which concepts and experiments to explore, studying the underlying mathematics, running simulations, examining results, and building an understanding of the implementation.

AI assistance was used for:
- Discussing approaches to different probability experiments.
- Explaining programming logic and implementation decisions.
- Improving code readability, structure, and organization.
- Reviewing and polishing parts of the implementation.

Some portions of the code were generated or substantially revised with AI assistance. I have used these explanations and discussions to develop my understanding of the code and the mathematical concepts behind it.

## 5. Technologies Used

- **Python** – Main programming language.
- **NumPy** – Numerical computations and simulations where applicable.
- **Matplotlib** – Data visualization and graphs.
- **CSV** – Storing simulation results.

## 6. Project Structure

```text
Probability_Playground/
│
├── coin_toss/
├── dice_simulation/
├── birthday_paradox/
├── monty_hall/
├── card_probability/
├── conditional_probability/
│
├── requirements.txt
└── README.md
```

## 7. Installation and Usage

Clone the repository:

```bash
git clone https://github.com/Pratham3009/Probability_Playground.git
```

Navigate into the project:

```bash
cd Probability_Playground
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run an experiment:

```bash
python3 coin_toss/coin_toss.py
```

Other experiments can be run by executing their respective Python files.

## 8. Future Improvements

Planned improvements include:

- Probability distributions.
- Expected value and variance.
- Binomial, Poisson, and Normal distributions.
- More advanced Monte Carlo experiments.
- Law of Large Numbers and Central Limit Theorem visualizations.
- An interactive web interface for running experiments.

## 9. Project Status

The project is under active development. More experiments, mathematical concepts, and visualizations will be added as development progresses.

---

**Probability Playground — Learning probability through mathematics, programming, and experimentation.**