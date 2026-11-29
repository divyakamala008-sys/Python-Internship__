student = {
    "name": "Divya",
    "age": 18,
    "mark": 90
}

# Get
print("Name:", student.get("name"))

# Keys
print("Keys:", student.keys())

# Values
print("Values:", student.values())

# Update
student.update({"mark": 95})
print("Updated Dictionary:", student)

# Items
print("Items:", student.items())