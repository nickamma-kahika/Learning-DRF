from django.db import models


class Teacher(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(null=False, blank=False)

    def __str__(self):
        return self.name
    