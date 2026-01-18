from django.db import models

# Create your models here.


class Employees(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='images')
    email_address = models.CharField(max_length=100 , unique=True)
    designation = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=12 , blank=True)
    # auto_now_add is good for once time modification of the filed on your model . when model is created and saved for the first time 
    crated_at = models.DateTimeField(auto_now_add=True)
    # auto_now will automatically update his field when ever we modify or saved her     
    updates_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.first_name