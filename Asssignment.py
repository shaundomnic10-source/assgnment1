# Asks the user for the max limit
upper_limit = int(input("Enter the upper limit? "))

# Printing the table header for the table
print("Number    Divisible by 2 and/or 3")

# Loop through numbers from 1 to the upper limit
for num in range(1, upper_limit + 1):

    # Makes sure if the number is divisible by both 2 and 3
    if num % 2 == 0 and num % 3 == 0:
        result = "both"

    # Check if the number is divisible by 2
    elif num % 2 == 0:
        result = "by 2"

    # Check if the number is divisible by 3
    elif num % 3 == 0:
        result = "by 3"

    # If it is not divisible by 2 or 3
    else:
        result = "neither"

    # Print the number and the result
    print(num, "      ", result)
