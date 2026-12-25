import pandas as pd
import matplotlib.pyplot as plt

# Read student dataset
data = pd.read_csv("students.csv")

# Subject names
subjects = ["Maths", "Science", "English", "Computer"]

# Check pass or fail
data["Result"] = data[subjects].ge(35).all(axis=1)

# Count pass and fail students
pass_count = (data["Result"] == True).sum()
fail_count = (data["Result"] == False).sum()

# Prepare chart data
labels = ["Pass", "Fail"]
values = [pass_count, fail_count]

# Create pie chart
plt.figure(figsize=(7, 7))

plt.pie(
    values,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Student Pass and Fail Percentage")

# Display chart
plt.show()

print("Passed Students:", pass_count)
print("Failed Students:", fail_count)