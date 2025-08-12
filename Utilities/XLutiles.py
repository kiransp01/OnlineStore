import openpyxl

def get_row(file,sheet_name):
    work_book = openpyxl.load_workbook(file)
    sheet = work_book[sheet_name]
    return sheet.max_row

def get_column(file,sheet_name):
    work_book = openpyxl.load_workbook(file)
    sheet= work_book[sheet_name]
    return sheet.max_column

def read_data(file,sheet_name,row_num,col_num):
    work_book = openpyxl.load_workbook(file)
    sheet = work_book[sheet_name]
    return sheet.cell(row_num,col_num).value

def write_data(file,sheet_name,row_num,col_num,data):
    work_book = openpyxl.load_workbook(file)
    sheet = work_book[sheet_name]
    sheet.cell(row_num,col_num).value = data
    work_book.save(file)
    work_book.close()