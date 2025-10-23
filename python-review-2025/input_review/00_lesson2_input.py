# Goal: show how input works, type conversion, and basic math output.

print("Welcome! We'll do some math.\n")
# Input functions always return a string.
# Input functions allow us to prompt the user for information

name = input("What's your name? ")
birth_month = input(f"Hello, {name}! What month is your birthday in? ")
print(f"Oh, I get it! So, your birthday is in {birth_month}, {name}! That's cool!")
# Get two numbers from the user and ask for their name to personalize the experience

num1 = int(input("Let's play a game, now! Choose a number: "))
num2 = int(input("Alright! Now, choose another number: "))
print("Here's your result:", num1 + num2)
print("Isn't it cool?")















# Student  notes (say out loud):

        # “input() is always text. That’s why we convert.”

        # “float() lets us do decimal math; int() is only whole numbers.”

        # “Division by zero crashes programs—so we check first.”

        # “{value:.2f} rounds to 2 decimals right in the f-string.”

# Common pitfalls to point out:

        # Forgetting to cast → "3" + "4" becomes "34" (string concatenation)

        # Using ^ for exponent (Python uses **)

        # Missing quotes around string literals

        # Forgetting the f in f-strings