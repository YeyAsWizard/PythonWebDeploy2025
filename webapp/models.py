from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Assignment(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    assignedBy = models.CharField(null=True,max_length=100)
    assignedTo = models.CharField(null=True,max_length=100)
    contact = models.CharField(null=True,max_length=100)
    dueBy = models.DateField(null=True)
    complete = models.BooleanField(default=False)
    picture = models.ImageField(upload_to="images", null=True, blank=True)

    
    def __str__(self):
        return self.title
    
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    usertype = models.CharField(max_length=100, default='employee')

    def __str__(self):
        return self.user.username
    
class Action(models.Model):
    contactList = models.ForeignKey(Assignment, on_delete=models.CASCADE)
    actionDetail = models.TextField()
    
    def __str__(self):
        return self.contactList.topic