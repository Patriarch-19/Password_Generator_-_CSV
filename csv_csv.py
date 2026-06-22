import os
import csv
# Get current working directory
cwd = os.getcwd()
print("Current working directory:", cwd)

# ------------------ #

# Prompt for CSV filename
filename = input("Enter the name of the CSV file (e.g., data.csv): ")

# Check if file exists
if os.path.exists(filename):
    print("File existing")
    file_exists = True
else:
    print("File does not exist. Creating file")
    file_exists = False
    # Create file with headers
    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "age", "gender"])

# Prompt for user input
name = input("Enter your name: ")
age = input("Enter your age: ")
gender = input("Enter your gender: ")

# Write information to CSV file
with open(filename, mode="a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([name, age, gender])

print("Information successfully written to the CSV file")
