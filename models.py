# classes for option b
# structure adpated from Allen B think python 2nd edition 
class LabEquipment:# defines new class 
    def __init__(self,item_id,item_name,status = "available",borrower = "none"):
     # data is protected because of the double_ showing data is encapsulated
     self._item_id = item_id
     self._item_name = item_name
     self._status = status
     self._borrower = borrower
# private attributes above 
# below are getter method to safely read attributes 
     def get_item (self):
        return self._item_id
  # encapsulation
     def set_borrower(self, borrower_name) :
      if not borrower_name or borrower_name.strip() =="":
        print ("Error: borrower name cannot be blank")
        return False #refuses invalid informatipn

      self._borrower = borrower_name.strip()
      self._status = "on loan"
      return True
# status is reset to available when equipment is returned 
    def return_item(self):
     self._status = "Available"
     self.borrower = "None"
# flag an on-loan item as overdue
    def mark_overdue(self):
     if self._status == "on loan":
       self._status = "overdue"
       return True 
     return False

def get_details (self):
    #base method returning string , overridden by child classes 
    return f"ID :{self._item_id}|Name:{self._item_name} | Status:{self._status} | Borrower:{self._borrower}"

class Laptop(LabEquipment):
 def __init__(self,item_id,item_name,os_type,status ="available",borrower = "none"):
   # pass shared attributes to parent via super()
   super().__init__(item_id, item_name,status,borrower)
   self._os_type =os_type

   def get_os_type(self):
     return self.os_type

 def __str__(self):
   # polymorphism override parent_str_method to to os type
  base_info = super().__str__()
  return f"[LAPTOP] {base_info:} | Os:{self._os_type}"

 class ArduinoKit(LabEquipment):
  def __init__(self,item_id,item_name,component_count,status="available",borrower="none"):
#initialise parent attribute first
   super() .__init__(item_id,item_name,status,borrower)
   self.set_component_count(component_count)

   def set_component_count(self,count):
     #encapsulation check to make sure component is a positive integer
      try:
         val = int(count)
         if val > 0:
          self._component_count = val
          return True
         else:
          print("Error:component count must be greater than 0")
          self._component_count = 1
          return False
      except ValueError :
          print("Error:component count must be a valid integer")
          self._component_count = 1
          return self._component_count

 def get_component_count(self):
     return self._component_count

 def __str__(self):
    #polymorphism: override parent _str_method to add componenet count
   base_info = super().__str__()
   return f"[Arduinokit]{base_info} | components: {self._component_count}"

# quick test block recommend by allen 
if __name__ =="__main__":
   print("print testing models.py classes...\n")
   #instantiate a laptop object
   test_Laptop = Laptop("L010","Dell Xps","Windows 11")
   #instantiate an Arduinokit object
   test_ArduinoKit = ArduinoKit("A201","Starter sensor pack",15)
   # printing both objects 
   print (test_Laptop)
   print (test_ArduinoKit)





   
   