from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'

    def validate(self, data):
        if data.get('status') == 'done' and data.get('priority') == 'high':
            raise serializers.ValidationError("Нельзя: done + high")
        return data