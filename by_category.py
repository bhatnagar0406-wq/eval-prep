
import json

by_category = {}

with open("results.jsonl", "r", encoding="utf-8") as file:
    for line in file:
        try:
            dic = json.loads(line)
            category = dic["category"]
            is_correct = dic["is_correct"]
        except json.JSONDecodeError:
            print("Skipping line: not valid JSON ->", line.strip())
            continue
        except KeyError as e:
            print("Skipping line: missing field", e)
            continue

        if category not in by_category:
            by_category[category] = []

        by_category[category].append(is_correct)

for category, results in by_category.items():
    total = len(results)
    correct = sum(results)
    accuracy = (correct / total) * 100

    print(f"Category: {category}")
    print(f"Total questions: {total}")
    print(f"Correct answers: {correct}")
    print(f"Accuracy: {accuracy:.2f}%")
    print("--------------------")
