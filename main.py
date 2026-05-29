print('hello world')

#simple calculator 
a = int(input('Enter first number: '))
b = int(input('Enter second number:'))
print("Addition: ", a + b)
print("Subtraction: ", a - b)
print("Multiplication: ", a * b)    
print("Division: ", a / b)


# A bank management system
balance = 1000.0  # Initial balance
while True:
    print("\n===== Bank Management System =====")
    print("1.Check Balance")
    print("2.Deposit Money")
    print("3.Withdraw Money")
    print("4.Exit")

    choice = input("Enter your choice: ")

    #Check balance
    if choice == '1':
        print(f"Your current balance is: ${balance}")

    #Deposit money
    elif choice == '2':
        amount = float(input("Enter amount to deposit: "))
        balance += amount
        print(f"${amount} deposited successfully. New balance: ${balance}") 
    #Withdraw money
    elif choice == '3':
        amount = float(input("Enter amount to withdraw: "))
        if amount > balance:
            print("Insufficient funds. Transaction failed.")
        else:
            balance -= amount
            print(f"${amount} withdrawn successfully. New balance: ${balance}")

    #Exit
    elif choice == '4':
        print("Thank you for using the Bank Management System. Goodbye!")
        break
    #Invalid choice
    else:
        print("Invalid choice. Please try again.")   




#password generator----
import random
import string

length = int(input("Enter password length: "))

characters = string.ascii_letters + string.digits + string.punctuation

password = ""

for i in range(length):
    password += random.choice(characters)

print("Generated Password:", password)

