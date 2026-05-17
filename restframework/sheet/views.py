from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from google.oauth2 import service_account
from googleapiclient.discovery import build
from django.conf import settings
import os

class GoogleSheetDataAPI(APIView):
    """
    Fetch data from Google Sheets
    """
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        # Setup Google Sheets API
        SERVICE_ACCOUNT_FILE = os.path.join(settings.BASE_DIR, 'credentials', 'google_service_account.json')
        SCOPES = ['https://www.googleapis.com/auth/spreadsheets.readonly']
        
        credentials = service_account.Credentials.from_service_account_file(
            SERVICE_ACCOUNT_FILE, scopes=SCOPES
        )
        self.service = build('sheets', 'v4', credentials=credentials)
    
    def get(self, request):
        """
        GET method to fetch data from Google Sheets
        """
        try:
            # Your Google Sheet ID (from the URL)
            SPREADSHEET_ID = '1your-spreadsheet-id-here'
            
            # The range you want to fetch (e.g., 'Sheet1!A1:D10')
            RANGE_NAME = 'Sheet1!A:Z'  # Adjust as needed
            
            # Call the Sheets API
            sheet = self.service.spreadsheets()
            result = sheet.values().get(
                spreadsheetId=SPREADSHEET_ID,
                range=RANGE_NAME
            ).execute()
            
            values = result.get('values', [])
            
            if not values:
                return Response({
                    'message': 'No data found',
                    'data': []
                }, status=status.HTTP_200_OK)
            
            # Convert to list of dictionaries (assuming first row is headers)
            headers = values[0]
            data = []
            
            for row in values[1:]:
                # Handle rows with missing columns
                row_data = {}
                for i, header in enumerate(headers):
                    row_data[header] = row[i] if i < len(row) else ''
                data.append(row_data)
            
            return Response({
                'message': 'Data fetched successfully',
                'total_records': len(data),
                'data': data
            }, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({
                'error': str(e),
                'message': 'Failed to fetch data from Google Sheets'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class SyncGoogleSheetAPI(APIView):
    """
    Sync Google Sheets data with Django database
    """
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        SERVICE_ACCOUNT_FILE = os.path.join(settings.BASE_DIR, 'credentials', 'google_service_account.json')
        SCOPES = ['https://www.googleapis.com/auth/spreadsheets.readonly']
        
        credentials = service_account.Credentials.from_service_account_file(
            SERVICE_ACCOUNT_FILE, scopes=SCOPES
        )
        self.service = build('sheets', 'v4', credentials=credentials)
    
    def post(self, request):
        """
        POST method to sync Google Sheets with database
        """
        try:
            from .models import SheetData  # Import your model
            
            SPREADSHEET_ID = request.data.get('spreadsheet_id', '1your-default-id')
            RANGE_NAME = request.data.get('range', 'Sheet1!A:Z')
            
            # Fetch from Google Sheets
            sheet = self.service.spreadsheets()
            result = sheet.values().get(
                spreadsheetId=SPREADSHEET_ID,
                range=RANGE_NAME
            ).execute()
            
            values = result.get('values', [])
            
            if not values:
                return Response({
                    'message': 'No data to sync'
                }, status=status.HTTP_200_OK)
            
            headers = values[0]
            synced_count = 0
            updated_count = 0
            
            # Sync with database
            for row in values[1:]:
                if len(row) == 0:
                    continue
                    
                row_data = {}
                for i, header in enumerate(headers):
                    row_data[header] = row[i] if i < len(row) else ''
                
                # Update or create record (adjust based on your model)
                # Assuming you have a unique identifier field
                obj, created = SheetData.objects.update_or_create(
                    # Add your unique identifier here
                    identifier=row_data.get('id', ''),
                    defaults=row_data
                )
                
                if created:
                    synced_count += 1
                else:
                    updated_count += 1
            
            return Response({
                'message': 'Sync completed successfully',
                'new_records': synced_count,
                'updated_records': updated_count,
                'total': synced_count + updated_count
            }, status=status.HTTP_200_OK)
            
        except Exception as e:
            return Response({
                'error': str(e),
                'message': 'Sync failed'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)