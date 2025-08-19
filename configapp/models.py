from django.db import models

class Viloyat(models.Model):
    name = models.CharField(max_length=100)
    aholisi = models.IntegerField()
    hokimi = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Tuman(models.Model):
    name = models.CharField(max_length=100)
    hokimi = models.CharField(max_length=100)
    aholisi = models.IntegerField()
    viloyat = models.ForeignKey(Viloyat, related_name='tumans', on_delete=models.CASCADE)



    def __str__(self):
        return self.name

class Qishloq(models.Model):
    name = models.CharField(max_length=100)
    aholisi = models.IntegerField()
    tuman = models.ForeignKey(Tuman, related_name='qishloqs', on_delete=models.CASCADE)
    manzili = models.CharField(max_length=255, blank=True, null=True)
    mahalla_soni = models.IntegerField()


    def __str__(self):
        return self.name

# Create your models here.







