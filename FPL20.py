
import pandas as pd

# Read number of students
n = int(input())

# Store student records
data = []

for i in range(n):
    name, marks, attendance = input().split()
    data.append([name, int(marks), int(attendance)])

# Create Pandas DataFrame
df = pd.DataFrame(data, columns=["Name", "Marks", "Attendance"])

# Filter eligible students
eligible = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]

# Sort by marks descending and name alphabetically
eligible = eligible.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
)

# Display result
if eligible.empty:
    print("No Eligible Students")
else:
    print(eligible.to_string(index=False))

# Display total eligible students
print("Total Eligible Students:", len(eligible))