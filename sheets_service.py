import gspread
from google.oauth2.service_account import Credentials

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive"
]

SPREADSHEET_NAME = "Skylark_Database"

def get_client():
    creds = Credentials.from_service_account_file(
        "service_account.json",
        scopes=SCOPES
    )
    return gspread.authorize(creds)

def read_sheet(sheet_name):
    client = get_client()
    sheet = client.open(SPREADSHEET_NAME).worksheet(sheet_name)
    return sheet.get_all_records()

def assign_pilot_to_mission(pilot_name, project_id):
    client = get_client()
    sheet = client.open(SPREADSHEET_NAME).worksheet("Pilot_Roster")
    records = sheet.get_all_records()

    for i, row in enumerate(records):
        if row["name"] == pilot_name:
            sheet.update_cell(i + 2, 6, "Assigned")
            sheet.update_cell(i + 2, 7, project_id)
            return True
    return False

def assign_drone_to_mission(drone_id, project_id):
    client = get_client()
    sheet = client.open(SPREADSHEET_NAME).worksheet("Drone_Fleet")
    records = sheet.get_all_records()

    for i, row in enumerate(records):
        if row["drone_id"] == drone_id:
            sheet.update_cell(i + 2, 4, "Assigned")
            sheet.update_cell(i + 2, 5, project_id)
            return True
    return False
