from rest_framework import viewsets, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer

@api_view(['GET'])
def health_check(request):
    """Endpoint para verificar que la API está funcionando"""
    return Response({
        'status': 'OK',
        'message': 'API funcionando correctamente'
    }, status=status.HTTP_200_OK)