print("---------Welcome to the Tip calculator--------------")
bill=float(input("What was the total bill ?  \n"))
tip=int(input("how much tip would you like to give ? 10,12,or 15 ?  \n"))
tip_percentage=tip/100
total=float(bill*tip_percentage)
total_bill=total+bill
people=int(input("hom many people to split the bill ?\n"))
split=total_bill/people
print(f"each person should pay:{split}")