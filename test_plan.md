# Software Development Project -Test plan

**Module:** UFP0007 Fundamentals of computing and software Development
**Option:** Option B - Lab Equipment Loans Tracker
**Target File:** `main.py`/ `models.py`
---
## Summary of Test Cases

| Test # | Category |Menu Option / Functionality | Input Data |Expected Result |Actual Result| Status |
|---|---|---|---|---|---|---|---|
|**1** | Normal | 1. View All Equipment | Menu Choice: `1` | Displays all laptops and Arduino Kits with status and borrower details. | Displayed complete equipment list as expected. | **PASS** |
|**2** | Normal | 2. Lend Equipment | Choice:`2`<br>Item ID: `L101`<br>Borrower: `Alice Smith` | Update `L101` atatus to 'on loan' and borrower to 'Alice Smith'. | Item `L101` status changed to on loan. | **PASS**|
|**3** | Normal |3. Return Equipment | Choice:`3`<br>Item ID: `L101` | Resets `L101` status to 'available'and borrower to 'None'.| Item `L101`returned to available inventory. | **PASS** |
|**4** | Normal |4. Mark Overdue | Choice: `4`<br>Item ID:`L102` (on loan) | Changes `L102` status to 'overdue'. | Item `L102` status marked overdue. |**PASS** |
|**5** | Normal |5. Search Equipment | Choice: `5`<br>Search Query: `MacBook` | Returns matching item (`L102 MacBook Air`). | Returned 1 matching record for MacBook. | **PASS** |
|**6** | Normal |6. Save & Exit | Choice: `6` | Save all current records to `equipment.csv` and exists program. | CSV updated successfully; loop terminated. |**PASS** |
|**7** | Boundary | 2. Lend Equipment (Blank Borrower) | Choice: `2`<br>Item ID: `L102`<br>Borrower:` `(empty string) | Rejects blank borrower name and displays error message. | Error displayed: Borrower name cannot be blank. |**PASS**|
|**8** | Boundary | 3. Return Equipment (Already Available) | Choice: `3`<br>Item ID:`L101`(status:Available) | Displays warning that the item is already availabe. | Message displayed: Item L101 is already available. |**PASS**|
|**9** | Invalid | 2. Lend Equipment (Non-existent ID) | Choice: `2` <br>Item ID: `X999` | Displays error that equipment ID was not found. | Error displayed: Equipment with ID 'X999' not found. | **PASS** |
|**10** | Invalid | Main Menu Input Validation | Menu Choice: `abc` or `9` | Rejects selection with guardian pattern message to enter a number between 1 and 6. | Warning displayed: Invalid selection! Please enter 1-6. | **PASS** |