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

class laptop(LabEquipment)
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


   
   