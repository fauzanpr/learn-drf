from django.db import models
from category.models import Category
from tag.models import Tag

# Create your models here.
class Finance(models.Model):
    FINANCE_TYPE_CHOICES = [
        ("expense", "Expense"),
        ("income", "Income")
    ]
    
    name = models.CharField(max_length=255)
    finance_type = models.CharField(choices=FINANCE_TYPE_CHOICES)
    amount = models.IntegerField()
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    tags = models.ManyToManyField(
        Tag,
        related_name="finances"
    )