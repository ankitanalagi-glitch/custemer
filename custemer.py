customer_name = input("Enter the customer name: ")
balance = int(input("Enter the deposit amount: "))
withdraw = int(input("Enter the withdrawal amount: "))

if withdraw <= balance:
    balance = balance - withdraw
    print("Withdrawal successful")
else:
    print("Insufficient balance")

print("Customer name:", customer_name)
print("Initial amount:", balance + withdraw if withdraw <= balance else balance)
print("Withdrawal amount:", withdraw)
print("Available balance:", balance)
