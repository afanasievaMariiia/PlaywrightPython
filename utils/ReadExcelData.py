import os
import openpyxl

workbook = openpyxl.load_workbook("Table1.xlsx")
sheet = workbook.active
sheet.cell(row=1, column =3).value="Hello 1"
workbook.save("Table1.xlsx")
print(sheet.cell(row=1, column=3).value)


# path = os.path.join(os.path.dirname(__file__), "Table1.xlsx")
# workbook = openpyxl.load_workbook(path)
# sheet = workbook.active
# rows = sheet.max_row
# columns = sheet.max_column
# print(rows)
# print(columns)
#
# for rows in range(1, rows+1):
#     for columns in range(1, columns+1):
#         print(sheet.cell(row=rows, column=columns).value)
#         print()


