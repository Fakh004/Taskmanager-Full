from django.db import models

class TaskPro (models.Model):
    title = models.CharField(max_length=250)
    des = models.TextField()
    image = models.ImageField(upload_to='task_images/', null=True, blank=True)
    is_active = models.BooleanField (default=False)
    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.title