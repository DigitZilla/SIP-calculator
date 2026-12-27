while True:
	try:
		monthly = float(input("Monthly investment amount: "))
		annual_rate = float(input("Expected annual return (%): "))
		years = float(input("Investment period in years: "))
		inflation = float(input("Expected yearly inflation (%): "))
	except ValueError:
		print("Please enter numbers only.")
		continue
		
	status = input("Are you a filer? (yes/no): ")
	
	if status == "yes":
		tax_rate = 0.15
	elif status == "no":
		tax_rate = 0.30
	else:
		print("Please type yes or no.")
		continue
		
	i = annual_rate/12/100
	n = years * 12
	
	if i == 0:
		future_value = monthly * n
	else:
		future_value = monthly * (((1 + i) ** n - 1)/ i) *(1 + i)
	invested = monthly * n
	profit = future_value - invested
	
	tax = profit * tax_rate
	after_tax_value = future_value - tax
	real_value = after_tax_value / ((1 + inflation/100) ** years)
	
	print()
	print("=" * 50)
	print("SIP CALCULATION RESULT".center(50))
	print("=" * 50)
	print(f"{'Total invested' :<30}{invested:>20,.2f}")
	print(f"{'Estimated returns' :<30}{profit:>20,.2f}")
	print(f"{'Future value' :<30}{future_value:>20,.2f}")
	print("-" * 50)
	print(f"{'Tax' :<30}{tax:>20,.2f}")
	print(f"{'Value after tax' :<30}{after_tax_value:>20,.2f}")
	print("-" * 50)
	print(f"{'Inflation adjusted value' :<30} {real_value:>19,.2f}")
	print("=" * 50)
	
	print()
	again = input("Calculate another? (yes/no): ")
	if again.lower() == "no":
		break