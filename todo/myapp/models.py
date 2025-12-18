from django.db import models

# Create your models here.

# A model defines the structure of a database table.
# Django automatically creates the table using this model.
# “Create a table that stores name, email, and password.” 


class Todo(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=100)  # We'll store hashed password later
    def __str__(self):
        return self.name
    

class Task(models.Model):
    user = models.ForeignKey(Todo, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
