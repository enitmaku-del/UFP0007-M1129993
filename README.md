# UFP0007-M1129993

##Student Details
-**Student Number:**[M1129993]
-**Option Chosen:**Option B -Lab Equipment loans Tracker 
-**Module:** UFP0007 Fundamentals of Computing and Software Development

##Project Description
This application is a command-line inventory management tool designed to track lab equipment loans(such as Laptops and Arduino Kits) borrowed by university students.The program provides an interactive menu allowing users to view inventory, check out or lend equipment,return items, mark loans overdue, search records by ID or borrower, and save data persistently to a CSV file.

## File Structure
-'models.py' : contains the 'LabEquipment' base class and specialised 'Laptop' and 'ArduinoKit' subclasses.
-'main.py': Handles file I/O ('equipment.csv'), interactive menu navigation, and input validation.
-'equipment.csv': Stores inventory data persistently between application sessions.
-'test_plan.md' : Test plan covering normal, boundary, and invalid test cases.

## How to run the program
1.Open your terminal in VS Code within the repository folder.
2. Execute the following command:
```bash
python main.py
