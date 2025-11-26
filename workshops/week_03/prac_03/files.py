"""
Practical 3 Files
"""

# 1.
name = input("Your Name: ")
first_file = open("name.txt", "w")
print(name, file=first_file)
first_file.close()

# 2.
name = input("Your Name: ")
out_file = open("name.txt", "w")
print(name, file=out_file)
out_file.close()
in_file = open("name.txt")
for line in in_file:
    print(f"Hi {line.strip()}!")
in_file.close()

# 3.
with open("numbers.txt", "r") as in_file:
    numbers = [int(line.strip()) for line in in_file]
result = numbers[0] + numbers[1]
print(result)
in_file.close()

#4.
with open("numbers.txt", "r") as in_file:
    result = 0
    numbers = [int(line.strip()) for line in in_file]
    for n in numbers:
        result += n
print(result)
in_file.close()

