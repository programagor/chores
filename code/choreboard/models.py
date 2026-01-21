from django.db import models

import datetime
from django.utils import timezone


# Create your models here.

class ChoreCategory(models.Model):
    category_name = models.CharField(max_length=200)
    ordering = models.IntegerField()
    class Meta:
        ordering = ['ordering']
    def __str__(self):
        return(self.category_name)

class Chore(models.Model):
    chore_name = models.CharField(max_length=200)
    green = models.IntegerField()
    yellow = models.IntegerField()
    red = models.IntegerField()
    ordering = models.IntegerField()
    category = models.ForeignKey(ChoreCategory, on_delete=models.CASCADE)

    class Meta:
        ordering = ['ordering']
    def __str__(self):
        return(self.chore_name)

    def due_status(self):
        all_ticks = ChoreTick.objects.filter(chore_id=self.id)
        if all_ticks.count() < 1:
            return "red"
        days=(timezone.localdate()-all_ticks.latest('tick_time').tick_time).days

        if days <= self.green:
            return "green"
        elif days >= self.red:
            return "red"
        elif days >= self.yellow:
            return "yellow"
        else:
            return "white"
    def ratio(self,doer):
        all_ticks = ChoreTick.objects.filter(chore_id=self.id)
        my_ticks = all_ticks.filter(doer_id=doer.id)
        try:
            return( my_ticks.count()/all_ticks.count() )
        except:
            return(0)

class Doer(models.Model):
    doer_name = models.CharField(max_length=200)
    def __str__(self):
        return(self.doer_name)

class ChoreTick(models.Model):
    chore = models.ForeignKey(Chore, on_delete=models.CASCADE)
    tick_time = models.DateField()
    doer = models.ForeignKey(Doer, on_delete=models.CASCADE)

