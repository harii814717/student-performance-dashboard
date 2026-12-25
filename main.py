import pandas as pd

# Read student dataset
data = pd.read_csv("students.csv")

print("======================================")
print("     STUDENT PERFORMANCE ANALYSIS")
print("======================================")

# Subject list
subjects = ["Maths", "Science", "English", "Computer"]

# Calculate total and average
data["Total"] = data[subjects].sum(axis=1)
data["Average"] = data[subjects].mean(axis=1)

# Calculate percentage
data["Percentage"] = (data["Total"] / 400) * 100

# Pass or Fail condition
data["Result"] = data[subjects].ge(35).all(axis=1)

data["Result"] = data["Result"].map({
    True: "PASS",
    False: "FAIL"
})

# Display student results
print("\nSTUDENT RESULT ANALYSIS")
print(data[["Name", "Total", "Average",
            "Percentage", "Result"]])

# Count pass and fail students
pass_count = (data["Result"] == "PASS").sum()
fail_count = (data["Result"] == "FAIL").sum()

# Calculate pass percentage
total_students = len(data)

pass_percentage = (pass_count / total_students) * 100

print("\n======================================")
print("          CLASS RESULT")
print("======================================")

print("Total Students:", total_students)
print("Passed Students:", pass_count)
print("Failed Students:", fail_count)
print("Pass Percentage:", round(pass_percentage, 2), "%")