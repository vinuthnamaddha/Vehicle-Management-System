
vehicles = {}
class AdminPanel:

    def __init__(self,vehicles):
        self.vehicles = vehicles

    def add_Vehicle(self,vehicle_id,rent,model,vehicle_type):
        #self.vehicles["key"] = "value" > dictionary
        self.vehicles[vehicle_id] = {
            "number" : vehicle_id,
            "rent" : rent,
            "type" : vehicle_type,
            "model" : model,
            "available" : True
                            }
        print(f"vehicle: {vehicle_id} Added Successfully!")

    
        

    def view_inventory(self):
        print(self.vehicles)
        for each_vehicle in self.vehicles.values():
            print(f"{each_vehicle["type"]}-{each_vehicle["model"]}: rent-{each_vehicle["rent"]}-{each_vehicle["number"]}")

"""
{'number':"TS07GS9088','rent':'2300','type':'bike','model':'RE350}
{'number':"KA54HN9034','rent':'2900','type':'car','model':SWIFT_DZIRE'}
"""

        
        

if __name__ == "__main__":

    vehicles = {}
    admin = AdminPanel(vehicles)
    admin.add_Vehicle("TS07GS9088","2300","RE350","bike")
    admin.add_Vehicle("KA89GY9899","2300","RE350","car")
    admin.view_inventory()
