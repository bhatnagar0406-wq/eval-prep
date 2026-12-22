import csv
import json

def clean(text):
    return text.lower().strip()

correct_answer = 0
total_count = 0

with open("questions.csv", "r", encoding="utf-8") as csv_file:
    with open("results.jsonl", "w", encoding="utf-8") as out_file:
        reader = csv.DictReader(csv_file)

        for row in reader:
            total_count += 1

            if clean(row["correct"]) == clean(row["student"]):
                is_correct = 1
                correct_answer += 1
            else:
                is_correct = 0
                print("Wrong:", row["question"], "| expected:", row["correct"], "| got:", row["student"])

            record = {
                "question": row["question"],
                "correct": row["correct"],
                "student": row["student"],
                "is_correct": is_correct,
                "category": row["category"]
            }
            out_file.write(json.dumps(record) + "\n")

percent = round(correct_answer / total_count * 100, 1)
print("Right:", correct_answer, "out of", total_count)
print("Accuracy:", percent, "%")