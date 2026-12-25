import pandas as pd
import matplotlib.pyplot as plt

# Read student dataset
data = pd.read_csv("students.csv")

# Subject names
subjects = ["Maths", "Science", "English", "Computer"]

# Calculate average marks
average_marks = data[subjects].mean()

# Display average marks
print("SUBJECT-WISE AVERAGE MARKS")
print(average_marks)

# Create bar chart
plt.figure(figsize=(8, 5))

plt.bar(average_marks.index, average_marks.values)

# Add chart title and labels
plt.title("Subject-wise Average Marks")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")

# Display graph
plt.show()