#48. Create a simple ATM program.

print(" -- SIMPLE ATM PROGRAM -- ")

balance = int(input("Enter you Current Balance:"))

while True:
    print()
    print("(1) Withdraw Money")
    print("(2) Deposit Money")
    print("(3) Check Balance")
    print("(4) Quit/Exit")

    n = int(input("Enter your choice:"))
    print()

    if n == 1:
        x = int(input("Enter amount to be withdrawn:"))
        balance -= x
        print("Money Withdrawn")

    elif n == 2:
        x = int(input("Enter amount to be deposited:"))
        balance += x
        print("Money Deposited")

    elif n == 3:
        print(f"Current Balance : {balance}")

    elif n == 4:
        print("THANK YOU")
        break

    else:
        print("INVALID INPUT .")
        continue