from django.db import models
from django.contrib.auth.models import User #import user model
# Create your models here.
# 1. You define the model
# 2. Create migration: "Hey Django, I want a products table with these columns"
# 3. Apply migration: "Okay, now actually create that table in the database"

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=200) # char for headline, name, etc.
    description = models.TextField(null=True, blank=True) #give box for message
    complete = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    #how object should be represented as as string
    def __str__(self):
        return self.title
    
    #django specifically looks for 'ordering' in Meta!
    class Meta:
        ordering = ['complete']