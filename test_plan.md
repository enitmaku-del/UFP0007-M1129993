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
|**4** | Normal |4. Mark Overdue | Choice: `4`<br>Item ID
