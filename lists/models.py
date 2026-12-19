from django.db import models
from django.utils import timezone


class todolists(models.Model):
    task = models.CharField(max_length=30)
    completed = models.BooleanField(default=False)
    task_created_at = models.DateTimeField(auto_now_add=True,blank=True)


    def __str__(self):
        return self.task