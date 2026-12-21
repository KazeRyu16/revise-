from django.urls import path
from . import views

urlpatterns = [
    path('',views.home,name='home'),
    path('<int:pk>/',views.TaskDetailAPIview.as_view()),
    path('create/',views.CreateTodolist.as_view()),
    path('listall/',views.TaskListAll.as_view()),
    path('update/<int:pk>/',views.UpdateTodolist.as_view()),
 


]