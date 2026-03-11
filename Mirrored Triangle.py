def print_mirrored_triangle(rows):
    """
    Prints a mirrored right-angled triangle star pattern.
    """
    # Outer loop for the number of rows
    for i in range(1, rows + 1):
        # Inner loop to print leading spaces
        for j in range(rows - i):
            print(' ', end='')
        # Inner loop to print the stars
        # The number of stars increases with the row number
        for k in range(i):
            print('*', end='')
        # Move to the next line after each row is printed
        print()

# You can change or get the number of rows here from the user
try:
    num_rows = int(input("Enter the number of rows for the mirrored triangle: "))
    if num_rows > 0:
        print_mirrored_triangle(num_rows)
    else:
        print("Please enter a positive integer.")
except ValueError:
    print("Invalid input. Please enter an integer.")