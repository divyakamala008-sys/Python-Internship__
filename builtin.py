numbers = [10, 20, 30, 40, 50]

print("Length:", len(numbers))
print("Sum:", sum(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sorted:", sorted(numbers))

for index, value in enumerate(numbers):
    print(index, value)

names = ["Arun", "Priya", "Kumar"]

for name, mark in zip(names, numbers):
    print(name, mark)