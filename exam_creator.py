import random
import os

print("===============================================")
print(" Welcome to Professor Assistant Version 1.0 ")
print("===============================================\n")

# Ask professor name
professor_name = input("Please enter your name: ")
print(f"\nHello Professor {professor_name}!\n")

# Main loop to create multiple exams
while True:
    choice = input("Do you want me to help you create an exam (Yes | No)? ").lower()

    if choice == "no":
        print(f"\nThank you for using Professor Assistant, Professor {professor_name}. Goodbye!")
        break

    elif choice != "yes":
        print("Invalid choice. Please answer Yes or No.\n")
        continue

    # Ask for question bank file path
    filepath = input("\nPlease enter the path of the question bank file: ")

    # Check if file exists
    if not os.path.exists(filepath):
        print("Error: File not found. Please try again.\n")
        continue

    # Read the file
    with open(filepath, "r") as file:
        lines = file.readlines()

    # Clean the lines
    cleaned = [line.strip() for line in lines]

    # Validate even number of lines
    if len(cleaned) % 2 != 0:
        print("Error: The question bank file format is incorrect (must be question followed by answer).")
        continue

    # Build question-answer pairs
    pairs = []
    for i in range(0, len(cleaned), 2):
        question = cleaned[i]
        answer = cleaned[i + 1]
        pairs.append((question, answer))

    total_pairs = len(pairs)
    print(f"\nThis question bank contains {total_pairs} question-answer pairs.")

    # Ask how many questions professor wants
    try:
        amount = int(input("How many question-answer pairs do you want in your exam? "))
    except ValueError:
        print("Invalid number. Please try again.\n")
        continue

    if amount <= 0:
        print("Error: Amount must be greater than zero.\n")
        continue

    if amount > total_pairs:
        print("Error: You requested more questions than available.\n")
        continue

    # Random selection
    selected_pairs = random.sample(pairs, amount)

    # Ask where to save the exam
    output_file = input("Where do you want to save your exam (enter filename, e.g., exam1.txt)? ")

    # Write exam file
    with open(output_file, "w") as file:
        for question, answer in selected_pairs:
            file.write(question + "\n")
            file.write(answer + "\n\n")

    print(f"\nCongratulations Professor {professor_name}! Your exam has been created and saved in '{output_file}'.\n")
