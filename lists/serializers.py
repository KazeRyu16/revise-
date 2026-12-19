from django.http import JsonResponse
from .models import todolists
from rest_framework import serializers
from . import validators
from .validators import check_task_title


class todo_serializers(serializers.ModelSerializer):
    task = serializers.CharField(validators = [check_task_title])
    class Meta:
        model = todolists
        fields = ['id','task','completed','created_at']