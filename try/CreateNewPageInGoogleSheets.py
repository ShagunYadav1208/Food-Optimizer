# worksheet = sheet.add_worksheet(title="New Worksheet", rows="100", cols="20")

import gspread

gc = gspread.service_account(filename = 'key.json')
sh = gc.open_by_key('1B3m9PxHMx4CKvrgvN5VPa9clphj7kxeKw8mF_I9mOg4')
worksheet = sh.add_worksheet(title="Test3", rows="1000", cols="25")
print(f"Worksheet {worksheet.title} created successfully.")
print(worksheet)