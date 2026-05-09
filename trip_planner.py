#Ask user for destination



#Inputs 
destination =str(input ("Where are you traveling? "))
total_distance = float(input("How many miles is that? "))
miles_per_gallon = float(input("Enter the MPG (miles per gallon): "))  #it is the number that tell you how far a car can drive on just one gallon 

gas_price = float(input("What is the gas price currently? $"))
nights_stay = int(input("How many night are you staying: "))
hotel_cost_per_night= float(input("How much is the hotel per night $"))
food_budget_per_day = float(input("What is your daily food budget $"))
print()
#Calculation
gallons_needed = total_distance/miles_per_gallon          # from ct to florida  1,408 miles at 50 miles per galon
total_gas_cost = gallons_needed * gas_price
total_hotel_cost = nights_stay * hotel_cost_per_night
total_food_cost = (nights_stay +1) * food_budget_per_day
grand_total = total_gas_cost + total_hotel_cost + total_food_cost


print(f"{'=' *3} ROAD TRIP BUDGET PLANNER {'=' *3}")
print(f"\nDestination: {destination}")
print(f"Distance: {total_distance:.2f} miles")

print(f"\n{'-' *3} Cost Breakdown {'-' *3}")
print(f"Gas ({gallons_needed:.2f} gal @ ${gas_price:.2f}/gal):{' ' * 5}${total_gas_cost:.2f}")
print(f"Hotel ({nights_stay} nights @ ${hotel_cost_per_night:.2f}): {' ' * 5}${total_hotel_cost:.2f}")
print(f"Food ({(nights_stay + 1)} days @ ${food_budget_per_day:.2f}): {' ' * 9}${total_food_cost:.2f}")

print("-" * 35)

print (f"Estimated Total {' ' * 17}${grand_total:.2f}")
