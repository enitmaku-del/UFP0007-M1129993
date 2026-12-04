#option b : LabEquipment tracker 
import csv 
from models import LabEquipment ,Laptop, ArduinoKit

FILENAME = "equipment.csv"

def load_equipment():
#reads records from equipment.cvs and converts them them into object instances.
     equipment_list = []
     try: 
        with open(FILENAME,mode= "r",newline="",encoding="utf-8") as file:
         reader = csv.reader(file)
        for row in reader:
            if not row:
                continue
            #Row structure:[Type, ID,Name,Status,borrower,Extra]
            item_type, item_id, item_name, status, borrower, extra = row 

            if item_type == "Laptop":
                equipment_list.append(
                    Laptop(item_id, item_name,extra, status,borrower)
                )
            elif item_type == "ArduinoKit":
                equipment_list.append(
                    ArduinoKit(item_id, item_name, extra,status, borrower)
                )
     except FileNotFoundError:
    #Default starting inventory if equipment.csv does not exist yet 
      equipment_list =[
        Laptop("L101", "Dell XPS 13","Windows 11"),
        Laptop("L102", "Macbook Air","macOS"),
        ArduinoKit("A201","Sensor Kit A", 15),
        ArduinoKit("A202", "Robotics Kit B" , 20),

    ]
     return equipment_list

def save_equipement(equipment_list):
    #saves all current equipment objects back to equipment.csv.
   with open(FILENAME, mode="w" , newline="", encoding="utf-8") as file:
       writer = csv.writer(file)
       for item in equipment_list:
           if isinstance(item, Laptop):
               writer.writerow([
                   "Laptop",
                   item.get_item_id(),
                   item._item_name,
                   item.get_status(),
                   item.get_borrower(),
                   item.get_os_type(),
               ])
           elif isinstance (item, ArdunioKit):
               writer.writerow([
                   "ArduinoKit",
                   item.get_item_id(),
                   item._item_name,
                   item.get_status(),
                   item.get_borrower(),
                   item.get_component_count(),
               ])

def find_item_by_id(equipment_list,item_id):
    #helper function to find an equipment item by its id
    for item in equipment_list:
        if item.get_item_id().lower() ==item_id.lower().strip():
            return item
        return None

def main():
    #main interactive menu loop
    equipment_list = load_equipment()
    print("Welcome to the lab equipment loans tracker!")

    while True:
        print("\n" + "=" *40)
        print("           LAB EQUIPMENT MENU")
        print("=" * 40)
        print("1.View All Equipment")
        print("2.Lend Equipment")
        print("3.Return Equipment")
        print("4.Mark Equipment Overdue")
        print("5.Search Equipment (ID or Borower)")
        print("6.Save & Exit")

        choice = input("\nEnter choice (1-6): ").strip()

        #option 1: Display all equipment(polymorphism)
    if choice =="1":
        print("\n Current Inventory")
        for item in equipment_list:
            print(item) #Calls __str__polymorhically

        #option 2: Lend Equipment
    elif choice =="2":
        target_id =input("Enter Item ID to lend: ").strip()
        item = find_item_by_id(equipment_list, target_id)
        if item:
            if item.get_status().lower() !="available":
                print(f"Cannot lend: Item {target_id} is currently '{item.get_status()}'.")
            else:
                borrower_name = input("Enter Borrower Name: ").strip()
                if item.set_borrower(borrower_name):
                    print(f"Sucess! Item{target_id} lend to {borrower_name}.")
        else:
            print(f"Error: Equipment with ID '{target_id}' not found.")

        #option 3: Return Equipment
    elif choice == "3":
        target_id = input("Enter Item ID to return: ").strip()
        item = find_item_by_id(equipment_list, target_id)
        if item:
            if item.get_status().lower() == "available":
                print(f"Item {target_id} is a already availabe.")
            else:
                item.return_item()
                print(f"Succes! Item {target_id} has been returned.")
        else:
            print(f"Error:Equipment with ID '{target_id}' not found.")

    #option 4: Mark equipment overdue
    elif choice == "4":
        target_id = input("Enter Item ID to mark overdue: ").strip()
        item = find_item_by_id(equipment_list, target_id)
        if item:
            if item.mark_overdue():
                print(f"Item {target_id} marked as overdue.")
            else:
                print (f"Cannot mark overdue: Item status is '{item.get_status()}'.")
        else:
            print(f"Error: Equipment with ID '{target_id}'not found.")
    #option 5: search equipment 
    elif choice =="5":
        query =(
            input("Enter Item ID or Borrower Name to search: ")
            .strip()
            .lower()
        )
    results = [
        item
        for item in equipment_list
        if query in ite.get_item_id().lower()
        or query in item.get_borrower().lower ()
    ]
    if results:
        print(f"\n---Search Results ({len(results)})---")       
        for item in results:
            print(item)
    else:
        print (f" No equipment records matched '{query}'.")
 #option 6: Save & Exit
    elif choice == "6":
        save_equipment(equipment_list)
        print("\nInventory saved to equipment.csv. Goodbye!")
        break
 #Guardian pattern for invalid menu input
    else:
    print ("Invalid selection!Please enter a number between 1 and 6.")

if__name__=="__main__":
main()

    