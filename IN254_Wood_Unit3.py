import numpy as np
import prettytable as pt

#*********************************************************

#****Assignment 3 Section 1

#*********************************************************

# Create a 4X4 NumPy array with sales data
salesRegions = np.array([
    ["North", "South", "East", "West"],
    ["Bob", "Sue", "Nathan", "Wanda"],
    ["Stef", "Janice", "Henry", "Charles"],
    ["Ron", "Will", "Kimmy", "Pete"]
])

# Create a PrettyTable object
table = pt.PrettyTable()
table.field_names = salesRegions[0]  # Set the header row
# Add the data rows
for row in salesRegions[1:]:
    table.add_row(row)

# Print the table
print("Section 1: Two-dimensional NumPy Array")
print(table)

#*********************************************************

#****Assignment 3 Section 2

#*********************************************************

salesTeam = []


salesTeam.extend(salesRegions[1:,0])  # North Region Personnel

print("Section 2: NumPy Array")

# Print the amount of names in the NumPy array
print(f"There are {len(salesTeam)} names in the NumPy array")

salesTeam.extend(salesRegions[1:,1])  # South Region Personnel

# Check if "Stef" is in the salesTeam NumPy array
if "Stef" in salesTeam:
    print("Stef is in the salesTeam NumPy array")
else:
    print("Stef is not in the salesTeam NumPy array")

# Print the amount of names in the NumPy array after adding South Region personnel
print(f"There are {len(salesTeam)} names in the NumPy array")

# Remove Janice and Ron from the salesTeam NumPy array

salesTeam.remove("Janice")
salesTeam.remove("Ron")

# Print the amount of names in the NumPy array after removing Janice and Ron
print(f"There are {len(salesTeam)} names in the NumPy array")

print("Names currently in the salesTeam NumPy array")
# Print the names currently in the salesTeam NumPy array
for name in salesTeam:
    print(name)