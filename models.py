# classes for option b
# structure adpated from Allen B think python 2nd edition 
# classes for option b
# Structure adapted from Allen B. Downey's Think Python, 2nd edition.
class LabEquipment:
  def __init__(self, item_id, item_name, status="available", borrower="none"):
    self._item_id = item_id
    self._item_name = item_name
    self._status = status
    self._borrower = borrower

  def get_item(self):
    return self._item_id

  def set_borrower(self, borrower_name):
    if not borrower_name or borrower_name.strip() == "":
      print("Error: borrower name cannot be blank")
      return False
    self._borrower = borrower_name.strip()
    self._status = "on loan"
    return True

  def return_item(self):
    self._status = "available"
    self._borrower = "none"

  def mark_overdue(self):
    if self._status == "on loan":
      self._status = "overdue"
      return True
    return False

  def get_details(self):
    return (
      f"ID: {self._item_id} | Name: {self._item_name} | "
      f"Status: {self._status} | Borrower: {self._borrower}"
    )

  def __str__(self):
    return self.get_details()


class Laptop(LabEquipment):
  def __init__(self, item_id, item_name, os_type, status="available", borrower="none"):
    super().__init__(item_id, item_name, status, borrower)
    self._os_type = os_type

  def get_os_type(self):
    return self._os_type

  def __str__(self):
    return f"[LAPTOP] {super().__str__()} | OS: {self._os_type}"


class ArduinoKit(LabEquipment):
  def __init__(self, item_id, item_name, component_count, status="available", borrower="none"):
    super().__init__(item_id, item_name, status, borrower)
    self.set_component_count(component_count)

  def set_component_count(self, count):
    try:
      value = int(count)
    except (TypeError, ValueError):
      print("Error: component count must be a valid integer")
      self._component_count = 1
      return False

    if value <= 0:
      print("Error: component count must be greater than 0")
      self._component_count = 1
      return False
    self._component_count = value
    return True

  def get_component_count(self):
    return self._component_count

  def __str__(self):
    return f"[ArduinoKit] {super().__str__()} | Components: {self._component_count}"


# Quick test block
if __name__ == "__main__":
  print("Testing models.py classes...\n")
  test_Laptop = Laptop("L010", "Dell Xps", "Windows 11")
  test_ArduinoKit = ArduinoKit("A201", "Starter sensor pack", 15)
  print(test_Laptop)
  print(test_ArduinoKit)



   
   



