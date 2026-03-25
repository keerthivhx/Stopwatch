from django.db import models

class Lap(models.Model):
    time = models.CharField(max_length=20)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.time