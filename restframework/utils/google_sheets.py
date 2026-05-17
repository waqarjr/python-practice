# utils/google_sheets.py
import os
import gspread
from google.oauth2.service_account import Credentials
from django.conf import settings


def fetch_google_sheet(sheet_id, worksheet_name):
    creds_path = os.path.join(
        settings.BASE_DIR,
        "secrets",
        "service_account.json"
    )

    scopes = ["https://www.googleapis.com/auth/spreadsheets.readonly"]

    credentials = Credentials.from_service_account_file(
        creds_path,
        scopes=scopes
    )

    client = gspread.authorize(credentials)
    sheet = client.open_by_key(sheet_id)
    worksheet = sheet.worksheet(worksheet_name)

    return worksheet.get_all_records()
