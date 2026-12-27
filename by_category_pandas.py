import pandas as pd

df = pd.read_json("results.jsonl", lines=True)


# TASK 2: Display dataset information
print("Dataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns)

print("\nComplete dataset:")
print(df)


# TASK 3: Filter incorrect answers
print("\nIncorrect answers:")
print(df[df["student"] != df["correct"]])


# TASK 4: Count incorrect answers
incorrect_answers = df[df["student"] != df["correct"]].shape[0]

print("\nTotal incorrect answers:")
print(incorrect_answers)


# TASK 5: Filter and count correct answers
correct_answers = df[df["student"] == df["correct"]].shape[0]

print("\nTotal correct answers:")
print(correct_answers)


# TASK 6: Calculate accuracy
accuracy = correct_answers / len(df) * 100

print("\nAccuracy:")
print(accuracy, "%")


# TASK 7: Calculate incorrect percentage
incorrect_percentage = incorrect_answers / len(df) * 100

print("\nIncorrect percentage:")
print(incorrect_percentage, "%")


# TASK 8: Category-wise calculations

print("\nCorrect answers by category:")
print(df[df["student"] == df["correct"]].groupby("category").size())

print("\nIncorrect answers by category:")
print(df[df["student"] != df["correct"]].groupby("category").size())

print("\nCorrect percentage by category:")
correct_percentage_by_category = (
    df.groupby("category")["is_correct"].mean() * 100
)
print(correct_percentage_by_category)

print("\nIncorrect percentage by category:")
incorrect_percentage_by_category = (
    df[df["student"] != df["correct"]].groupby("category").size()
    / df.groupby("category").size() * 100
)
print(incorrect_percentage_by_category)


# TASK 9: Sorting

print("\nSorted by category:")
print(df.sort_values(by="category"))

print("\nSorted by correctness (incorrect first):")
print(df.sort_values(by="is_correct", ascending=True))

print("\nSorted by correctness (correct first):")
print(df.sort_values(by="is_correct", ascending=False))

print("\nSorted by category and correctness:")
print(df.sort_values(by=["category", "is_correct"]))

