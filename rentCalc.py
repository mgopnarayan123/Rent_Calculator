
#rent calculator in python - @mgopnarayan

## Inputs we need from the user
# Total rent
# Total food ordered for snacking
# Electricity units spend
# Charge per unit 
# Persons living in room/flat

## Output
# Total amount you've to pay is

print("==========================Rent Calculater Details==========================")

rent=int(input("Enter Your Hostel / Flat Rent="))
food=int(input("Enter the Amount of Food Ordered="))
electricity=int(input("Enter The Total Electricity Spend="))
charge_per_unit=int(input("Enter The Charge Per Unit="))
person=int(input("The Number Person Living in Room / Flat="))

total_bill= electricity * charge_per_unit
output=(rent+food+total_bill) // person
print("Each Person Will Pay=",output)