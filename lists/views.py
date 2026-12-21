from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import todolists
from django.forms import model_to_dict
from .serializers import todo_serializers
from rest_framework import generics


@api_view(['POST'])
def home(request):

    serializer = todo_serializers(data=request.data)
    if serializer.is_valid():
        instance = serializer.save()
        print(instance)
        return Response(serializer.data)
    return Response({"Invalid data"},status=400)

    # instance = todolists.objects.order_by("?").first()
    # data = {}
    # if instance:
    #     # data = model_to_dict(instance,fields=['id','task','completed','task_created_at','days_left'])
    #     data = todo_serializers(instance).data
    # return Response(data)

class TaskDetailAPIview(generics.RetrieveAPIView):
    queryset = todolists.objects.all()
    serializer_class = todo_serializers
    lookup_field = 'pk'

class TaskListAll(generics.ListAPIView):
    queryset = todolists.objects.all()
    serializer_class = todo_serializers

class CreateTodolist(generics.CreateAPIView):
    queryset = todolists.objects.all()
    serializer_class = todo_serializers

class UpdateTodolist(generics.UpdateAPIView):
    queryset = todolists.objects.all()
    serializer_class = todo_serializers
    lookup_field = 'pk'
