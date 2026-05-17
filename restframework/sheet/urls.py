from django.urls import path
from .views import GoogleSheetDataAPI, SyncGoogleSheetAPI

urlpatterns = [
    # Fetch data from Google Sheets (read-only)
    path('google-sheet/', GoogleSheetDataAPI.as_view(), name='google-sheet-data'),
    
    # Sync Google Sheets with database
    path('sync-sheet/', SyncGoogleSheetAPI.as_view(), name='sync-google-sheet'),
]