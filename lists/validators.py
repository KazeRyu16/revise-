from rest_framework import serializers
from .models import todolists

def check_task_title(value):
    extra = todolists.objects.filter(task__iexact = value)
    if extra.exists():
        raise serializers.ValidationError(f"{value} is already listed")
    return value