print("Select your ride:")
print("1. Car")
print("2. Bike")
choice = int(input("Enter your choice: "))
if (choice == 1):
    print(" What type of bike? ")
    print("1. Mountain Bike")
    print("2. Road Bike")
    bike_choice = int(input("Enter your choice: "))
    if (bike_choice == 1):
        print("You have selected Mountain Bike.")
    elif (bike_choice == 2):
        print("You have selected Road Bike.")
elif (choice == 2):
    print(" What type of car? ")
    print("1. Sedan")
    print("2. SUV")
    car_choice = int(input("Enter your choice: "))
    if (car_choice == 1):
        print("You have selected Sedan.")
    elif (car_choice == 2):
        print("You have selected SUV.")
else:
    print("Invalid choice. Please select either 1 or 2.")