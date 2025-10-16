from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import ToDo
from .serializers import ToDoSerializer
from rest_framework.views import APIView
from rest_framework import status

# Create your views here.


class ToDoListAPIView(APIView):
    def get(self, request):
        todo = ToDo.object.all()
        serializer = ToDoSerializer(todo, many=True)
        return Response(serializer.data)
    
    def post(self, request):
        serializer = ToDoSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ToDoDetailAPIView(APIView):
    def get_object(self, pk):
        try:
            return ToDo.objects.get(pk=pk)
        except ToDo.DoesNotExist:
            return None

    def get(self, request, pk):
        todo = self.get_object(pk)
     
        if not todo:
            return Response({
                'error': 'Student topilmadi'
            }, status=status.HTTP_404_NOT_FOUND
            )

        serializer = ToDoSerializer(ToDo)
        return Response(serializer.data)
    
    def put(self, request, pk):
        todo = self.get_object(pk)
        if not todo:
            return Response({
               'error': 'Student topilmadi'
            }, status=status.HTTP_404_NOT_FOUND
            )
        
        seralizer = ToDoSerializer(ToDo, data=request.data)
        if seralizer.is_valid():
            seralizer.save()
            return Response(seralizer.data)
        return Response(seralizer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def patch(self, request, pk):
        student = self.get_object(pk)
        if not ToDo:
            return Response({
                'error': 'Student topilmadi'
            }, status=status.HTTP_404_NOT_FOUND
            )
        
        serializer = ToDoSerializer(ToDo, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, pk):
        return Response({
           'error': 'Student topilmadi' 
        }, status=status.HTTP_404_NOT_FOUND
        ) 
        todo.delete()
        return Response({
            'message': 'Student ochirildi'
        }, status=status.HTTP_204_NO_CONTENT
        )