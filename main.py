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





#Employemenet management system

import pandas as pd
import os

FILE_NAME = "employees.csv"

# Create CSV file if not exists
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=["ID", "Name", "Department", "Salary", "Attendance"])
    df.to_csv(FILE_NAME, index=False)


class EmployeeManagement:

    def add_employee(self):
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        dept = input("Enter Department: ")
        salary = float(input("Enter Salary: "))

        df = pd.read_csv(FILE_NAME)

        new_employee = {
            "ID": emp_id,
            "Name": name,
            "Department": dept,
            "Salary": salary,
            "Attendance": 0
        }

        df = pd.concat([df, pd.DataFrame([new_employee])], ignore_index=True)
        df.to_csv(FILE_NAME, index=False)

        print("Employee Added Successfully!")

    def view_employees(self):
        df = pd.read_csv(FILE_NAME)

        if df.empty:
            print("No Employees Found!")
        else:
            print(df)

    def update_salary(self):
        emp_id = input("Enter Employee ID: ")

        df = pd.read_csv(FILE_NAME)

        if emp_id in df["ID"].astype(str).values:
            new_salary = float(input("Enter New Salary: "))
            df.loc[df["ID"].astype(str) == emp_id, "Salary"] = new_salary
            df.to_csv(FILE_NAME, index=False)

            print("Salary Updated Successfully!")
        else:
            print("Employee Not Found!")

    def mark_attendance(self):
        emp_id = input("Enter Employee ID: ")

        df = pd.read_csv(FILE_NAME)

        if emp_id in df["ID"].astype(str).values:
            index = df[df["ID"].astype(str) == emp_id].index[0]
            df.at[index, "Attendance"] += 1

            df.to_csv(FILE_NAME, index=False)

            print("Attendance Marked!")
        else:
            print("Employee Not Found!")


ems = EmployeeManagement()

while True:

    print("\n===== Employee Management System =====")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Update Salary")
    print("4. Mark Attendance")
    print("5. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        ems.add_employee()

    elif choice == "2":
        ems.view_employees()

    elif choice == "3":
        ems.update_salary()

    elif choice == "4":
        ems.mark_attendance()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")