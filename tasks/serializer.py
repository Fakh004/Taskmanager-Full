from rest_framework import serializers
from .models import TaskPro

class TasksSerializers (serializers.ModelSerializer):
    class Meta:
        model = TaskPro
        fields = '__all__'