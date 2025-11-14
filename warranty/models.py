from django.db import models
from django.conf import settings


def warranty_upload_path(instance, filename):
    # store by user id folder
    return f'warranties/user_{instance.user.id}/{filename}'


class Warranty(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='warranties')
    item_name = models.CharField(max_length=255)
    expiry_date = models.DateField()
    file = models.FileField(upload_to=warranty_upload_path)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item_name} ({self.user})"
