
import json

# 1. Create an empty dictionary
by_category = {}

# 2. Open results.jsonl in read mode
with open("results.jsonl", "r", encoding="utf-8") as file:

    # 3. Read one line at a time
    for line in file:

        # 4. Convert JSON string into Python dictionary
        dic = json.loads(line)

        # 5. Extract category and correctness
        category = dic["category"]
        is_correct = dic["is_correct"]

        # 6. If category doesn't exist, create an empty list
        if category not in by_category:
            by_category[category] = []

        # 7. Add 1 or 0 to the category list
        by_category[category].append(is_correct)


# 8. Calculate category-wise accuracy
for category, results in by_category.items():

    total = len(results)
    correct = sum(results)

    accuracy = (correct / total) * 100

    print(f"Category: {category}")
    print(f"Total questions: {total}")
    print(f"Correct answers: {correct}")
    print(f"Accuracy: {accuracy:.2f}%")
    print("--------------------")
