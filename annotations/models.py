from django.db import models
from django.contrib.auth.models import User


class UploadedImage(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="uploaded_images"
    )

    image = models.URLField()
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image {self.id}"


class Annotation(models.Model):
    image = models.ForeignKey(
        UploadedImage,
        related_name="annotations",
        on_delete=models.CASCADE
    )

    polygon = models.JSONField()

    label = models.CharField(
        max_length=100,
        default="Tumor"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Annotation {self.id}"