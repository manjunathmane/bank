inbal=int(input("Enter the initial balance:"))
depmon=int(input("Enter the amount to be deposited:"))
updated_balance = inbal+depmon
print("Initial balance: ",{inbal})
print("Deposit: ", {depmon})
print("New balance after deposit: ", {updated_balance})
withdraw=int(input("Enter the amount to be withdrawn:"))
fin_bal=updated_balance-withdraw
print("Final Balance ", {fin_bal})

