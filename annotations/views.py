import os
import uuid

from rest_framework import status, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import UploadedImage, Annotation
from .serializers import UploadedImageSerializer, AnnotationSerializer

from supabase import create_client


SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


class ImageUploadViewSet(viewsets.ModelViewSet):
    serializer_class = UploadedImageSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UploadedImage.objects.filter(
            user=self.request.user
        ).prefetch_related("annotations")

    def create(self, request, *args, **kwargs):

        image = request.FILES.get("image")

        if image is None:
            return Response(
                {"detail": "Image is required."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        filename = f"{uuid.uuid4()}-{image.name}"

        supabase.storage.from_("annotations").upload(
            filename,
            image.read(),
            {
                "content-type": image.content_type,
            },
        )

        image = supabase.storage.from_("annotations").get_public_url(
            filename
        )

        uploaded = UploadedImage.objects.create(
            user=request.user,
            image=image,
        )

        serializer = self.get_serializer(uploaded)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
        )

    def destroy(self, request, *args, **kwargs):

        image = self.get_object()

        if image.user != request.user:
            return Response(
                status=status.HTTP_403_FORBIDDEN
            )

        try:
            file_name = image.image_url.split("/")[-1]

            supabase.storage.from_("annotations").remove(
                [file_name]
            )
        except Exception:
            pass

        image.delete()

        return Response(status=status.HTTP_204_NO_CONTENT)


class AnnotationViewSet(viewsets.ModelViewSet):
    serializer_class = AnnotationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Annotation.objects.filter(
            image__user=self.request.user
        )

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(
            data=request.data
        )

        serializer.is_valid(raise_exception=True)

        image = serializer.validated_data["image"]

        if image.user != request.user:
            return Response(
                {"detail": "Permission denied."},
                status=status.HTTP_403_FORBIDDEN,
            )

        annotation = Annotation.objects.create(
            image=image,
            polygon=serializer.validated_data["polygon"],
            label=serializer.validated_data["label"],
        )

        return Response(
            AnnotationSerializer(annotation).data,
            status=status.HTTP_201_CREATED,
        )

    def update(self, request, *args, **kwargs):

        annotation = self.get_object()

        serializer = self.get_serializer(
            annotation,
            data=request.data,
        )

        serializer.is_valid(raise_exception=True)

        annotation.polygon = serializer.validated_data["polygon"]
        annotation.label = serializer.validated_data["label"]

        annotation.save()

        return Response(
            AnnotationSerializer(annotation).data
        )

    def destroy(self, request, *args, **kwargs):

        annotation = self.get_object()

        annotation.delete()

        return Response(
            status=status.HTTP_204_NO_CONTENT
        )