from django.urls import path
# from .views import student_list, student_detail
from .views import ToDoListAPIView, ToDoDetailAPIView


urlpatterns = [
    
    path('ToDos/', ToDoListAPIView.as_view()),
    path('Todos/<int:pk>/', ToDoDetailAPIView.as_view())
]

