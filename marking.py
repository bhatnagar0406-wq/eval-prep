correct = ["Paris", "Rome", "Delhi"]
student = ["Paris", "Milan", "Delhi"]

score = 0
for i in range(len(correct)):
    if correct[i] == student[i]:
        score = score + 1

print("Right answers:", score)
print("Accuracy:", score / len(correct))
