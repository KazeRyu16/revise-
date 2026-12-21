from .models import todolists
from rest_framework import serializers
from .validators import check_task_title


class todo_serializers(serializers.ModelSerializer):
    class Meta:
        model = todolists
        fields = ['id',
                  'task',
                  'completed',
                  'task_created_at',
                  'days_left',
                  ]
