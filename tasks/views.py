from rest_framework import viewsets, permissions
from rest_framework.exceptions import ValidationError
from .models import Task
from .serializers import TaskSerializer
import traceback

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        queryset = Task.objects.filter(user=self.request.user)
        date_param = self.request.query_params.get('date')
        if date_param:
            queryset = queryset.filter(due_date=date_param)
        return queryset

    # We override the main 'create' method to intercept and debug the 500 crash
    def create(self, request, *args, **kwargs):
        try:
            return super().create(request, *args, **kwargs)
        except Exception as e:
            # Captures the full Python traceback trace log
            exact_error = traceback.format_exc()
            
            # Print it directly to your terminal screen for easy reading
            print("\n" + "="*50 + "\n🔥 EXACT BACKEND CRASH REASON:\n" + exact_error + "="*50 + "\n")
            
            # Force Django to send this exact reason straight to your Next.js console/alert modal
            raise ValidationError({
                "detail": f"Backend Error: {str(e)}",
                "traceback": exact_error.split('\n')[-3:] # Last few crucial traceback lines
            })

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)