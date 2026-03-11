import openpyxl

def get_login_data():

    workbook = openpyxl.load_workbook(
        "C:/Users/WINDOW 11/PycharmProjects/WiproCapstoneProject/data/login_data.xlsx"
    )

    sheet = workbook.active

    data = []

    for row in sheet.iter_rows(min_row=2, values_only=True):

        # Skip empty rows
        if row[0] is None:
            continue

        data.append(row)

    return data