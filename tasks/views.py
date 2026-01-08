from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import TaskPro
from .serializer import TasksSerializers

@api_view(["GET","POST"])
def tasks_api_view(request):
    if request.method == "GET":
        queryset = TaskPro.objects.all()
        title = request.GET.get("title")
        if title:
            queryset = queryset.filter(title__icontains=title)

        serializer = TasksSerializers(queryset, many=True)
        return Response(serializer.data)
    
    if request.method == "POST":
        serializer = TasksSerializers(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST0)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])

def task_detail_api_view(request, pk):
    try:
        task = TaskPro.objects.get(pk=pk)
    except TaskPro.DoesNotExist:
        return Response(
            {"detail": "Zadacha ne naydena"},
            status=status.HTTP_404_NOT_FOUND
        )
    
    if request.method == "GET":
        serializer = TasksSerializers(task)
        return Response(serializer.data)
    
    if request.method == 'PUT':
        serializer = TasksSerializers(task, data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'PATCH':
        serializer = TasksSerializers(task, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':
        task.delete()
        return Response({'message': "Deleted sucessfully"}, status=status.HTTP_204_NO_CONTENT)
            
        



