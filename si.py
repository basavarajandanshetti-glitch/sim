import sys

# Default values
principal = 1000
rate = 5
time = 2

if len(sys.argv) == 4:
    print("Using user-provided values")
    principal = float(sys.argv[1])
    rate = float(sys.argv[2])
    time = float(sys.argv[3])
else:
    print("Using default values (1000, 5%, 2 years)")

simple_interest = (principal * rate * time) / 100
print(f"Simple Interest = {simple_interest}")

