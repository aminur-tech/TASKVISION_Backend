from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    # Explicitly define tags as a JSONField serializer type to match the model mapping
    tags = serializers.JSONField(required=False, default=list)

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'status', 'priority', 'due_date', 'tags']
        read_only_fields = ['id']

    def validate_tags(self, value):
        # Fallback safeguard in case a malformed string slipstreams past the frontend
        if isinstance(value, str):
            import json
            try:
                value = json.loads(value)
            except ValueError:
                return [t.strip() for t in value.split(',') if t.strip()]
        if not isinstance(value, list):
            raise serializers.ValidationError("Tags must be structured as a valid list array.")
        return value