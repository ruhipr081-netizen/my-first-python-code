 

print ("=" * 40)
print ("PERSONAL BUDGET CALCULATOR")
print ("=" * 40)

print ("\n --- INCOME ---")
salary = float(input("Enter salary:  Rs."))
freelance = float(input("Enter other income:  Rs."))

total_income = salary + freelance

print ("\n --- EXPENSES ---")
rent = float(input("Enter rent:  Rs."))
food = float(input("Enter food:  Rs."))
transport = float(input("Enter transport:  Rs."))
others= float(input("Enter others:  Rs."))

total_expenses = rent+food+transport+others

balance = total_income - total_expenses

print ("\n" + "="*40)
print ("      BUDGET REPORT")
print ("="*40)

print (f"\nTotal Income: Rs.{total_income: }")
print (f"Total Expenses: Rs.{total_expenses: }")
print (f"Balance: Rs.{balance: }")

print()
if balance > 0:
    print ("Great Job! You Have A SURPLUS.")
    print  ("Try saving or investing the money")

elif balance < 0:
    print ("Warning! You have a DEFLICT. ")    
    print ("Your expenses are more than your income")

else:
    print ("You are breaking even.")    
    print ("Try to save atleast a little every month")

print ("\n"+ "="*40)
