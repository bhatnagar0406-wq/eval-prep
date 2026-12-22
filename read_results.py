import json

total = 0
correct = 0

with open("results.jsonl", "r", encoding="utf-8") as json_file:
    for line in json_file:
        row = json.loads(line)
        total += 1
        correct += row["is_correct"]

if total == 0:
    print("No results found")
else:
    accuracy = round(correct / total * 100, 1)
    print(f"Right: {correct} out of {total}")
    print(f"Accuracy: {accuracy}%")
