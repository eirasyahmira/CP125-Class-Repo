# programmer's name = Eira Syahmira Binti Eddie
# problem description = A Python program that allows a user to log in to an ATM using a PIN with at most 3 attempts.

# Prompt user input and Read input
def login(correct_pin):
    attemps = 0

# Loop to give the user at most 3 tries
    while attemps < 3:
        entered_pin = input("Enter PIN: ")

        if entered_pin == correct_pin:
            print ("Access granted")
            return 
        else:
            print ("Wrong PIN")
            attemps += 1

# Displayed only after 3 wrong tries        
    print("Account locked")
# Main part of the program
login("1234")