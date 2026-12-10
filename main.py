print("Welcome to the tip calculator!")

bill = float(input("What was the total bill? $"))
tip = int(input("What percentage tip would you like to give? 10 12 15 "))
final_tip = int(tip) / 100 + 1
final_bill = bill * final_tip
people = int(input("How many people to split the bill? "))
total = round((final_bill / people), 2)

print(f"Each person should pay: ${total}")

# 12% = 12 / 100 = 0.12

# total = 150
#
# print(150 * 1.12)