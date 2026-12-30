import matplotlib.pyplot as plt 
from statsmodels.stats.power import NormalIndPower
from statsmodels.stats.proportion import proportion_effectsize
gains = list(range(1, 11))
print(gains)
accuracies = [round(0.80 + gain / 100, 2) for gain in gains]
print(accuracies)

sample_sizes = []
analysis = NormalIndPower()
for accuracy in accuracies:
    effect_size = proportion_effectsize(accuracy, 0.80)
    sample_size = analysis.solve_power(
        effect_size=effect_size,
        alpha=0.05,
        power=0.80,
        ratio=1.0,
        alternative="larger",
    )
    sample_sizes.append(sample_size)

plt.plot(gains, sample_sizes, marker="o")
plt.xlabel("Accuracy gain (%)")
plt.ylabel("Required sample size per group")
plt.title("Sample size for 80% power")
plt.grid(True)
plt.yscale("log")
plt.savefig("power_curve.png")
