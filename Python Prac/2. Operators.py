"""

Question 1: Employee Monthly Salary & Savings Calculator 💰
An employee receives a monthly salary and manages their expenses.
Suppose:
- Basic salary = ₹40,000
- HRA = 20% of basic salary
- DA = 10% of basic salary
- Monthly expenses = ₹12,000
- Monthly savings = Remaining salary after expenses
Your task:
Write a function that accepts:
1. Basic salary
2. Monthly expenses
Calculate and return:
1. HRA
2. DA
3. Gross salary (Basic salary + HRA + DA)
4. Monthly savings (Gross salary − Monthly expenses)

QUESTION 2: Travel Expense Calculator 🚗
A person plans a trip with these expenses:
- Petrol cost = ₹2,000
- Food cost = ₹1,500
- Hotel cost = ₹3,000
- Other expenses = ₹500
- Number of travellers = 2
Your task:
Write a function that accepts all five values and calculates:
1. Total trip expense.
2. Expense per person.

QUESTION 3: Online Food Order Calculator 🍕
A food delivery application has the following order details:
- Pizza price = ₹250
- Burger price = ₹120
- Number of pizzas = 2
- Number of burgers = 3
- Discount = 15%
- Delivery charge = ₹50
- Platform fee = ₹10
Your task:
Write a function that accepts all seven values and returns:
1. Total food cost.
2. Discount amount.
3. Final payable amount.

QUESTION 4: Fuel Expense Calculator 🚗
A person travels using a car.
- Total distance travelled = 450 km
- Mileage of car = 15 km per litre
- Petrol price = ₹105 per litre
- Parking charges = ₹200
- Toll charges = ₹150
- Number of passengers = 3
Your task:
Write a function that accepts all six values and returns:
1. Total petrol required.
2. Total travel expense.
3. Expense per passenger.

QUESTION 5: Monthly Electricity and Water Bill Calculator 🏠
A family receives the following monthly bills:
- Electricity units consumed = 250
- Electricity price per unit = ₹8
- Water units consumed = 30
- Water price per unit = ₹5
- Maintenance charge = ₹500
- Discount = 10%
Your task:
Write a function that accepts all six values and returns:
1. Total electricity bill.
2. Total water bill.
3. Total bill before discount.
4. Final bill after discount and maintenance charge.

"""

#1
def EMS_and_SC(basic_salary, monthly_expense):
    HRA = (basic_salary * 20) / 100
    DA = (basic_salary * 10) / 100
    Gross_salary = basic_salary + HRA + DA
    Monthly_savings = Gross_salary - monthly_expense
    return HRA, DA, Gross_salary, Monthly_savings
  
basic_salary = 40000
monthly_expense = 12000
print(EMS_and_SC(basic_salary, monthly_expense))

#2
def TEC(Petrol_cost, Food_cost, Hotel_cost, Other_expenses, Number_of_travellers):
    total_trip_expense = Petrol_cost + Food_cost + Hotel_cost + Other_expenses
    Expense_per_person = total_trip_expense / Number_of_travellers
    return total_trip_expense, Expense_per_person

Petrol_cost = 2000
Food_cost = 1500
Hotel_cost = 3000
Other_expenses = 500
Number_of_travellers = 2
print(TEC(Petrol_cost, Food_cost, Hotel_cost, Other_expenses, Number_of_travellers))

#3
def OFOC(Pizza_price, Burger_price, Number_of_pizzas, Number_of_burgers,
         Discount, Delivery_charge, Platform_fee):
    pizza = Pizza_price * Number_of_pizzas
    burger = Burger_price * Number_of_burgers
    total_food_cost = pizza + burger
    discount_amount = (total_food_cost * Discount) / 100
    final_payment = total_food_cost - discount_amount + Delivery_charge + Platform_fee
    return total_food_cost, discount_amount, final_payment

Pizza_price = 250
Burger_price = 120
Number_of_pizzas = 2
Number_of_burgers = 3
Discount = 15
Delivery_charge = 50
Platform_fee = 10
print(OFOC(
    Pizza_price, Burger_price, Number_of_pizzas, Number_of_burgers,
    Discount, Delivery_charge, Platform_fee
))

#4
def FEC(Total_distance_travelled, Mileage_of_car, Petrol_price,
        Parking_charges, Toll_charges, Number_of_passengers):
    total_petrol_required = Total_distance_travelled / Mileage_of_car
    total_petrol_cost = total_petrol_required * Petrol_price
    total_travel_expenses = total_petrol_cost + Parking_charges + Toll_charges
    expenses_per_passenger = total_travel_expenses / Number_of_passengers
    return total_petrol_required, total_travel_expenses, expenses_per_passenger
          
Total_distance_travelled = 450
Mileage_of_car = 15
Petrol_price = 105
Parking_charges = 200
Toll_charges = 150
Number_of_passengers = 3
print(FEC(
    Total_distance_travelled,
    Mileage_of_car,
    Petrol_price,
    Parking_charges,
    Toll_charges,
    Number_of_passengers
))

#5
def ME_and_WBC(Electricity_consumed, Electricity_price,
               Water_consumed, Water_price,
               Maintenance_charge, Discount):
    total_electricity_bill = Electricity_consumed * Electricity_price
    total_water_bill = Water_consumed * Water_price
    total_bill_before_discount = total_electricity_bill + total_water_bill
    discount_amount = (total_bill_before_discount * Discount) / 100
    final_bill = total_bill_before_discount - discount_amount + Maintenance_charge
    return (total_electricity_bill, total_water_bill,
            total_bill_before_discount, final_bill)

Electricity_consumed = 250
Electricity_price = 8
Water_consumed = 30
Water_price = 5
Maintenance_charge = 500
Discount = 10
print(ME_and_WBC(
    Electricity_consumed, Electricity_price,
    Water_consumed, Water_price,
    Maintenance_charge, Discount
))
