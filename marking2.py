import csv
def clean(text):
    return text.lower().strip()

correct_answer=0
total_count=0

with open("questions.csv", encoding="utf-8") as f:
    reader=csv.DictReader(f)
    for row in reader:
        total_count=total_count+1
        if clean(row["correct"])==clean(row["student"]):
            correct_answer+=1
        else:
            print("Wrong:",row["question"], "expected:", row["correct"], "got:", row["student"])

print("Right:", correct_answer, "out of",  total_count)
print("Accuracy:",round(correct_answer/total_count*100,1),"%")


