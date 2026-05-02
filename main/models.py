from tkinter.constants import CASCADE

from django.db import models
from django.core.validators import ValidationError, FileExtensionValidator, MinValueValidator, MinLengthValidator, \
    MaxValueValidator

from django.contrib.auth.models import User
from django.forms.models import modelform_defines_fields


class Category(models.Model):
    name = models.CharField(max_length=255,unique=True)


    def __str__(self):
        return self.name

    def __repr__(self):
        return f"pk:{self.pk}. Name:{self.name}"

class Author(models.Model):

    MILD=[
        ('mild_a',"Miloddan Avvalgi"),
        ('mild','Milodiy')
    ]

    full_name=models.CharField(max_length=255)
    address=models.CharField(max_length=255,null=True,blank=True)
    birth_year=models.PositiveSmallIntegerField()
    died_year=models.PositiveSmallIntegerField(null=True,blank=True,help_text='tirik bolsa yil kiritmang')
    mild=models.CharField(choices=MILD,default='mild')

    def __str__(self):
        return self.full_name

class Publisher(models.Model):
    name=models.CharField(max_length=255,unique=True)
    address=models.CharField(max_length=150)

    def __str__(self):
        return self.name




class Ads(models.Model):
    name=models.CharField(max_length=255)
    description = models.TextField(max_length=100,null=True,blank=True)
    image = models.ImageField(upload_to='images/',null=True,blank=True)
    video = models.FileField(upload_to="videos/", null=True, blank=True,
                             validators=[FileExtensionValidator(['mp4', 'avi', 'mov'])])
    price = models.DecimalField(max_digits=10, decimal_places=2,
                                validators=[MinValueValidator(0), MaxValueValidator(99999999.99)])
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    author=models.ManyToManyField(Author,related_name='ads')
    publisher=models.ForeignKey(Publisher,on_delete=models.SET_NULL,null=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    def __repr__(self):
        return f"pk:{self.pk}. Name:{self.name}"


class Comment(models.Model):
    text=models.TextField(max_length=500)
    created=models.DateTimeField(auto_now_add=True)
    ads=models.ForeignKey(Ads,on_delete=models.CASCADE)
    user=models.ForeignKey(User,on_delete=models.SET_NULL,null=True)
    edited=models.BooleanField(default=False)

    def __str__(self):
        return self.user.username

    def __repr__(self):
        return f"pk:{self.pk}. Name:{self.text}"



class AdsMark(models.Model):
    ads=models.ForeignKey(Ads,on_delete=models.CASCADE,related_name='adsmark')
    user=models.ForeignKey(User,on_delete=models.CASCADE)


    def __str__(self):
        return f"{self.user.username} -> {self.ads.name}"