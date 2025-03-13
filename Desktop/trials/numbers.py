import random

# Function to generate a single MTN Rwanda phone number
def generate_mtn_number():
    return "078" + ''.join(random.choices('0123456789', k=7))

# Generate 10000 phone numbers
phone_numbers = [generate_mtn_number() for _ in range(10000)]

# File path where the numbers will be saved
file_path = r'C:\Users\SHEMA\Documents\travail\mtn_rwanda_numbers.txt'

# Write the phone numbers to the file
with open(file_path, 'w') as file:
    for number in phone_numbers:
        file.write(number + '\n')

print(f"Successfully generated 10,000 phone numbers and saved to {file_path}")
