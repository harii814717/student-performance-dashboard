import pandas as pd
import matplotlib.pyplot as plt

# Read student dataset
data = pd.read_csv("students.csv")

# Subject columns
subjects = ["Maths", "Science", "English", "Computer"]

# Calculate total marks
data["Total"] = data[subjects].sum(axis=1)

# Display student total marks
print("STUDENT-WISE PERFORMANCE")
print(data[["Name", "Total"]])

# Create bar chart
plt.figure(figsize=(10, 6))

plt.bar(data["Name"], data["Total"])

# Add title and labels
plt.title("Student-wise Total Marks Analysis")
plt.xlabel("Student Names")
plt.ylabel("Total Marks")

# Set Y-axis limit
plt.ylim(0, 400)

# Display grid
plt.grid(axis="y", linestyle="--", alpha=0.5)

# Display chart
plt.show()