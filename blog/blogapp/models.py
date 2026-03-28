from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class MakePost(models.Model):
    FullName = models.CharField (max_length=40, null=True, blank=True)
    Title = models.CharField (max_length=50, null=True, blank=True)
    Content = models.TextField (null=True, blank=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey('Category', on_delete=models.SET_NULL, null=True, blank=True)
    Images = models.ImageField(upload_to='BlogImages/', null=True, blank=True)
    CreatedAt= models.DateTimeField(auto_now_add=True)
    UpdatedAt = models.DateTimeField (auto_now=True)

class Category(models.Model):
    name = models.CharField(max_length=50, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)



