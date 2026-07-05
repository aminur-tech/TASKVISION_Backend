from django.db import models
from django.contrib.auth.models import User

class UploadedImage(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='images')
    # Stores the image file (Pillow handles the binary data validation)
    image = models.ImageField(upload_to='annotations/images/')
    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"Image {self.id} by {self.user.username}"


class Annotation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='annotations')
    image = models.ForeignKey(UploadedImage, on_delete=models.CASCADE, related_name='polygons')
    # Stores dynamic shapes as JSON coordinates, e.g., [{"x": 12, "y": 45}, {"x": 80, "y": 90}]
    points = models.JSONField() 
    label = models.CharField(max_length=100, blank=True, default="Polygon")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Polygon {self.id} on Image {self.image.id}"