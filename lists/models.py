from django.db import models
from django.utils import timezone


class todolists(models.Model):
    task = models.CharField(max_length=30)
    completed = models.BooleanField(default=False)
    task_created_at = models.DateTimeField(auto_now_add=True,blank=True)
    due_date = models.DateTimeField(null=True,blank=True)


    @property
    def days_left(self):
        if self.due_date and self.task_created_at:
            return  (self.due_date - self.task_created_at).days
        return None


    def __str__(self):
        return self.task