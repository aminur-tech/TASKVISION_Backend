from rest_framework import serializers
from .models import UploadedImage, Annotation

class AnnotationSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())

    class Meta:
        model = Annotation
        fields = '__all__'


class UploadedImageSerializer(serializers.ModelSerializer):
    user = serializers.HiddenField(default=serializers.CurrentUserDefault())
    # Sub-serialize related saved shapes so the canvas can load them instantly
    polygons = AnnotationSerializer(many=True, read_only=True)

    class Meta:
        model = UploadedImage
        fields = ['id', 'user', 'image', 'uploaded_at', 'polygons']