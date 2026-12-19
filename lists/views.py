from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import todolists
from django.forms import model_to_dict
from . serializers import todo_serializers


@api_view(['GET'])
def home(request):
    model_data = todolists.objects.order_by("?").first()
    data = {}
    if model_data:
        data = model_to_dict(model_data)
    return Response(data)
