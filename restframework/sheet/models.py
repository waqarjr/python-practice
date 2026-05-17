from django.db import models

class SheetData(models.Model):
    """
    Model to store Google Sheets data
    Adjust fields based on your Google Sheet structure
    """
    identifier = models.CharField(max_length=255, unique=True)  # Unique ID from sheet
    name = models.CharField(max_length=255, blank=True, null=True)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    
    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    last_synced = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'sheet_data'
        ordering = ['-updated_at']
    
    def __str__(self):
        return f"{self.identifier} - {self.name}"


class SyncLog(models.Model):
    """
    Track sync history
    """
    sync_date = models.DateTimeField(auto_now_add=True)
    records_synced = models.IntegerField(default=0)
    records_updated = models.IntegerField(default=0)
    status = models.CharField(max_length=20, choices=[
        ('success', 'Success'),
        ('failed', 'Failed'),
        ('partial', 'Partial')
    ])
    error_message = models.TextField(blank=True, null=True)
    
    class Meta:
        db_table = 'sync_logs'
        ordering = ['-sync_date']
    
    def __str__(self):
        return f"Sync on {self.sync_date} - {self.status}"