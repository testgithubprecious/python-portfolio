from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

# Packages imported and initialized
Report = CoffeeMaker()
menu = Menu()
money = MoneyMachine()

profit = 0
is_on = True
while is_on:
    options = menu.get_items()
    user_choice = input(f"What would you like? ({options[:-1]}): ")
    if user_choice == "off":
        is_on = False
    elif user_choice == "report":
        Report.report()
        money.report()
    else:
        drink = menu.find_drink(user_choice)
        if Report.is_resource_sufficient(drink) and money.make_payment(drink.cost):
            Report.make_coffee(drink)
        
            
