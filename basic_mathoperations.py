#Basic_math_operations.py

def main():
  print("Basic Mathematical operations progran")

try:
  # taking input from the user
num1=float(input("Enter the first number: "))
num2=float(input("Enter the second number: "))

# Basic mathematical operations  


addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1/num2  

# handling division by zero

if num2 !=0:
  division = num1/num2
else:
  division = "undefined (cannot divide by zero)"

# Displaying the results
print("\n===results ===")
print(f"Addition: {num1} + {num2} = {addition}")
print(f"subtraction: {num1} - {num2} = {subtraction}")
print(f"multiplication: {num1} * {num2} = {multiplication}")
print(f"Division: {num1}/{num2} = {Division}")

except valueEroor: print("INvalid input! please enter number of your values")
