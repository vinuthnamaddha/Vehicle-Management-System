class CustomerPanel:


    def __init__(self,customer_data,vehicles_data):
        self.customer_data = customer_data
        self.vehicles_data = vehicles_data


    def register(self,aadhaar,name,age,mob_num):

        self.customer_data  [aadhaar] = {
            "cust_name":name,
            "cust_age":age,
            "cust_num":mob_num,
            "aadhaar":aadhaar
        }
        print(f"customer : {name} was added successfully!!")

    def view_vehicles(self,aadhaar):
        if aadhaar not in self.customer_data.keys():
            print("please register first!!")
            return
        
        for each_vehicle in self.vehicles_data.values():
            if each_vehicle["available"]:
                print(f"{each_vehicle["type"]}-{each_vehicle["model"]}: rent-{each_vehicle["rent"]},vehicle number:{each_vehicle["number"]}")
        


    def rent_vehicle(self,aadhaar,vehicle_number):
        if aadhaar not in self.customer_data.keys():
            print("please register first!!")
            return
        
        

    def return_vehicle(self):
        pass


if __name__ == "__main__":
    customer_data ={}
    vehicles = {'TS07GS9088': {'number': 'TS07GS9088', 'rent': '2300', 'type': 'bike', 'model': 'RE350', 'available': False},
                 'KA89GY9899': {'number': 'KA89GY9899', 'rent': '2300', 'type': 'car', 'model': 'RE350', 'available': True}}
    customer = CustomerPanel(customer_data,vehicles)
    customer.register("3326","dinesh",32,9080)
    customer.view_vehicles("3367")