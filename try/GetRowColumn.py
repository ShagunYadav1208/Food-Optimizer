import gspread

gc = gspread.service_account(filename = 'key.json')
sh = gc.open_by_key('1B3m9PxHMx4CKvrgvN5VPa9clphj7kxeKw8mF_I9mOg4')
worksheet = sh.sheet1

#convert number to column letter    
def colnum_string(n):
    string = ""
    while n > 0:
        n, remainder = divmod(n - 1, 26)
        string = chr(65 + remainder) + string
    return string

cell = worksheet.find("Alok Yadav",in_column=1)

#get row number
row = worksheet.find("Alok Yadav",in_column=1).row
#get column number
col = worksheet.find("Alok Yadav",in_column=1).col

col_start = colnum_string(col)
row_len = len(worksheet.row_values(row))
col_end = colnum_string(row_len)
print("range is: %s%s:%s%s" % (col_start, row, col_end, row))