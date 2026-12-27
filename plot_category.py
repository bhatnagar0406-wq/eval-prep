import pandas as pd 
import matplotlib.pyplot as plt
#TASK 1: Read JSONL file
df= pd.read_json("results.jsonl", lines=True)

# TASK 2: Calculate category-wise accuracy
accuracy=df.groupby("category")["is_correct"].mean()*100

# TASK 3: Create bar chart
plt.bar(accuracy.index, accuracy.values)

# TASK 4: Add title and labels
plt.title("category-wise accuracy")
plt.xlabel("category")
plt.ylabel("accuracy")

# TASK 5: Save chart
plt.savefig("category_accuracy.png")

print("Chart saved successfully!")