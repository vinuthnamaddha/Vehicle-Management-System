from src.admin import AdminPanel
from src.customer import CustomerPanel

def main():
    vehicles = {}
    admin = AdminPanel(vehicles)
    while True:
        print("*******************************")

        print("welcome to dinesh rentals")

        print("*******************************")
        print("choose an option")
        print("1. admin panel")
        print("2.customer panel")
        print("3.exit the application")
        user_input = input("enter your choice 1/2/3: ")

        if user_input == "3":
            print("Exiting....")
            break
        elif user_input == "1":
             while True:

                print("*******************************")

                print("welcome to Admin panel")

                print("*******************************")
                print("choose an option")
                print("1.Add vehicle")
                print("2.View inventory")
                print("3.exit the admin panel")
                admin_choice = input("enter your choice 1/2/3: ")
                if admin_choice == "3":
                    print("exiting admin panel")
                    break
                elif admin_choice == "1":
                    vehicle_id=input("enter the vehicle ID: ")
                    rent=input("enter the vehicle rent: ")
                    model=input("enter the vehicle model: ")
                    vehicle_type=input("enter the vehicle type: ")
                    admin.add_Vehicle(vehicle_id,rent,model,vehicle_type)
                elif admin_choice == "2":
                    admin.view_inventory()
                else:
                    print("invalid input,try again")
            
        elif user_input == "2":
            while True:

                print("*******************************")

                print("welcome to Customer panel")

                print("*******************************")
                print("choose an option")
                print("1.Register")
                print("2.View vehicles")
                print("3.Rent a vehicle")
                print("4.Return a vehicle")
                print("5.Exit the customer panel")
                customer_input = input("enter your choice 1/2/3/4/5: ")
                if customer_input == "5":
                    print("exiting customer panel")
                    break
                elif customer_input == "1":
                    pass
                elif customer_input == "2":
                    pass
                elif customer_input == "3":
                    pass
                elif customer_input == "4":
                
                    pass
                else:
                    print("invalid input,try again")
            pass
        else:
            print("invalid input,try again")

        


main()


    

        