from django.db import models

class ImageText(models.Model):
    image = models.ImageField(upload_to='uploads/')
    extracted_text = models.TextField()
    json_data = models.JSONField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)  # 👈 Add this

    def __str__(self):
        return f"ImageText {self.id}"
    