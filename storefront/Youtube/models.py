from django.db import models

class Profile(models.Model):
    full_name=models.CharField(max_length=200)
    contact_no=models.IntegerField()
    email=models.EmailField()
    pub_date=models.DateTimeField("date published")
    
    def _str_(self):
        return self.full_name