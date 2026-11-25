class LabEquipment:
    def __init__(self,item_id,item_name,status = "available",borrower = "none"):
     self._item_id = item_id
     self._item_name = item_name
     self._status = status
     self._borrower = borrower

     def get_item (self):
        return self._item_id

     def set_borrower(self, borrower_name) :
      if not borrower_name or borrower_name.strip() =="":
        print ("Error: borrower name cannot be blank")
        return False 

      self._borrower = borrower_name.strip()
      self._status = "on loan"
      return True

    def return_item(self):
     self._status = "Available"
     self.borrower = "None"

    def mark_overdue(self):
     if self._status == "on loan":
       self._status = "overdue"
       return True 
     return False

def get_details (self):
    return f"ID :{self._item_id}|Name:{self._item_name} | Status:{self._status} | Borrower:{self._borrower}"

