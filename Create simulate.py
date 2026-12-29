import numpy as np
import matplotlib.pyplot as plt

# Simulation settings
p = 0.7
repeats = 1000
sample_sizes = [10, 100, 1000]

# Make results reproducible
np.random.seed(42)


# Method 1: Simulation using a loop
def simulate_loop(n, p, repeats):
    results = []

    for _ in range(repeats):
        x = np.random.rand(n)
        correct = np.sum(x < p)
        accuracy = correct / n * 100
        results.append(accuracy)

    return np.array(results)


# Method 2: Simulation using NumPy Binomial
def simulate_binomial(n, p, repeats):
    correct_counts = np.random.binomial(n, p, size=repeats)
    accuracy = correct_counts / n * 100

    return accuracy


# Run experiments for all sample sizes
for n in sample_sizes:

    loop_scores = simulate_loop(n, p, repeats)
    binomial_scores = simulate_binomial(n, p, repeats)

    # Calculate theoretical standard error in percentage points
    theoretical_se = np.sqrt(p * (1 - p) / n) * 100

    print(f"\nSample size: {n}")

    print("Loop Mean:", np.mean(loop_scores))
    print("Loop Standard Deviation:", np.std(loop_scores))

    print("Binomial Mean:", np.mean(binomial_scores))
    print("Binomial Standard Deviation:", np.std(binomial_scores))

    print("Theoretical Standard Error:", theoretical_se)

    # Create and save histogram
    plt.hist(binomial_scores, bins=20)
    plt.xlabel("Accuracy (%)")
    plt.ylabel("Frequency")
    plt.title(f"Distribution of Model Accuracy (n={n})")

    plt.savefig(f"scores_n{n}.png")
    plt.clf()


    import pandas as pd
import numpy as np

scores = [70, 75, 80, 80, 85, 85, 90, 90, 95, 30]

# NumPy standard deviation
print("NumPy SD:", np.std(scores))

# Pandas standard deviation
series = pd.Series(scores)
print("Pandas SD:", series.std())






