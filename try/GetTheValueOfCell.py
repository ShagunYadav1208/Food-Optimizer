import gspread

gc = gspread.service_account(filename = 'key.json')
sh = gc.open_by_key('1B3m9PxHMx4CKvrgvN5VPa9clphj7kxeKw8mF_I9mOg4')
worksheet = sh.sheet1

cell = worksheet.cell(4, 2)

# Get the value of the cell
value = worksheet.cell(4, 2).value

# Print the value of the cell
print(value)