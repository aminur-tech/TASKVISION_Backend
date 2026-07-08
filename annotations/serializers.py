from rest_framework import serializers
from .models import UploadedImage, Annotation


class AnnotationSerializer(serializers.ModelSerializer):
    # Frontend expects "points", but database stores "polygon"
    points = serializers.JSONField(source="polygon")

    class Meta:
        model = Annotation
        fields = [
            "id",
            "image",
            "points",
            "label",
            "created_at",
        ]


class UploadedImageSerializer(serializers.ModelSerializer):
    # Frontend expects "image"
    image = serializers.CharField(read_only=True)

    # Return all annotations for this image
    polygons = AnnotationSerializer(
        source="annotations",
        many=True,
        read_only=True
    )

    class Meta:
        model = UploadedImage
        fields = [
            "id",
            "image",
            "uploaded_at",
            "user",
            "polygons",
        ]
        read_only_fields = [
            "id",
            "user",
            "uploaded_at",
            "polygons",
        ]