from django.db import models

class Kategoriya(models.Model):
    nomi = models.CharField(max_length=100)

    def __str__(self):
        return self.nomi

class Soat(models.Model):
    nomi = models.CharField(max_length=150)
    kategoriya = models.ForeignKey(Kategoriya, on_delete=models.CASCADE)
    narx = models.IntegerField()
    tavsif = models.TextField()

    def __str__(self):
        return self.nomi
