from django.db import models

# Create your models here.
class Tag(models.Model):
    name = models.CharField(max_length=255)
    color = models.CharField(max_length=255, blank=True, null=True)
    
    def __str__(self):
        return self.name