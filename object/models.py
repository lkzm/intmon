from django.db import models

class System(models.Model):
    name=models.CharField(max_length=255, blank=True)
    api_base=models.URLField(max_length=200)
    user=models.CharField(max_length=255, blank=True)
    password=models.CharField(max_length=255, blank=True)
    token=models.CharField(max_length=255, blank=True)
    proj_base = models.URLField(max_length=200)
    ala_base = models.URLField(max_length=200)


class SysFunction(models.Model):
    name=models.CharField(max_length=255, blank=False)
    url=models.CharField(max_length=200)
    syst=models.ForeignKey(System, on_delete=models.CASCADE)

class Project (models.Model):
    syst=models.ForeignKey(System, on_delete=models.CASCADE)
    name=models.CharField(max_length=255, blank=False)
    int_id=models.IntegerField(default=0)
    url=models.URLField(max_length=200)
    status=models.CharField(max_length=255, default='Offline') #-1 alarm

class Monitor (models.Model):
    proj=models.ForeignKey(Project, on_delete=models.CASCADE)
    time=models.DateTimeField()


class Alarm (models.Model):
    proj=models.ForeignKey(Project, on_delete=models.CASCADE)
    time=models.DateTimeField()
    int_id=models.IntegerField(default=0)
    type=models.CharField(max_length=255, blank=False)
    url=models.URLField(max_length=200)
    details=models.TextField(blank=True)

# Create your models here.
