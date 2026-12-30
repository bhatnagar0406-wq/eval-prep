import numpy as np 
np.random.seed(42)
disagreements = 18 
a_won = 12
repeats=10000
results=[]
for i in range(repeats):
    flips=np.random.rand(disagreements)<0.5
    a_wins=np.sum(flips)
    results.append(a_wins)

results=np.array(results)
one_sided = np.mean(results >= a_won)
two_sided=np.mean((results>=a_won)|(results<=disagreements-a_won))
print("One sided:",one_sided)
print("Two sided:",two_sided)

binomial_results = np.random.binomial(disagreements, 0.5, size=repeats)
binomial_one_sided=np.mean(binomial_results>=a_won)
binomial_two_sided=np.mean((binomial_results>=a_won) | (binomial_results<=disagreements - a_won))

print("Binomial one-sided:", binomial_one_sided)
print("Binomial two-sided:", binomial_two_sided)
    



