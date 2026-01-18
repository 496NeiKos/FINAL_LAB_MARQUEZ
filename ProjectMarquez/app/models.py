from django.db import models
from django.urls import reverse
from django.conf import settings

class ProjectAuthorize(models.Model):
    name = models.CharField(max_length=50)
    address = models.TextField(max_length=300)

class Agency(models.Model):
    name = models.CharField(max_length=50)
    president = models.CharField(max_length=50)

class Location(models.Model):
    name = models.CharField(max_length=50)
    scope = models.CharField(max_length=50)

# class User(models.Model):
#     name = models.CharField(max_length=50)
#     email = models.EmailField(max_length=50)
#     password = models.CharField(max_length=50)
#     city = models.CharField(max_length=50)
#     age = models.IntegerField()

class Project(models.Model):
    title = models.CharField(max_length=50)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    gov_agency = models.ForeignKey("Agency", on_delete=models.CASCADE)
    description = models.TextField()
    purpose = models.TextField()
    beneficiary = models.TextField()
    budget = models.DecimalField(max_digits=11, decimal_places=4)
    cost = models.DecimalField(max_digits=11, decimal_places=4)
    date = models.DateField()
    status = models.CharField(max_length=50)
    authorizer = models.ForeignKey("ProjectAuthorize", on_delete=models.CASCADE)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("project_detail", kwargs={"pk": self.pk})