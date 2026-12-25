# report_pipeline.py

source_file = "student_names.txt"
output_file = "student_report.txt"

# Create a sample source file
with open(source_file, "w") as file:
    file.write("John\n")
    file.write("Mary\n")
    file.write("David\n")
    file.write("Grace\n")
    file.write("Peter\n")

# STEP 1: Read the source data
with open(source_file, "r") as file:
    names = file.readlines()

# STEP 2: Process the data in memory
cleaned_names = [name.strip() for name in names if name.strip()]

report_lines = [
    "STUDENT REPORT",
    "====================",
    f"Total Students: {len(cleaned_names)}",
    "",
]

for number, name in enumerate(cleaned_names, start=1):
    report_lines.append(f"{number}. {name}")

# STEP 3: Write the processed report to a new file
with open(output_file, "w") as file:
    file.write("\n".join(report_lines))

print("Report created successfully!")
print(f"Report saved to {output_file}")
