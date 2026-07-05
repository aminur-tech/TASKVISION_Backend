from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import UploadedImage, Annotation
from .serializers import UploadedImageSerializer, AnnotationSerializer

class ImageUploadViewSet(viewsets.ModelViewSet):
    serializer_class = UploadedImageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        # Isolate access to own uploaded image set
        return UploadedImage.objects.filter(user=self.request.user)


class AnnotationViewSet(viewsets.ModelViewSet):
    serializer_class = AnnotationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Annotation.objects.filter(user=self.request.user)