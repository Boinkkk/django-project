import uuid

from django.db import models

# Create your models here.
class KnowledgeBase(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    content = models.TextField()
    source_type = models.CharField(max_length=50)
    tags = models.JSONField(default=list)
    vector_id = models.CharField(max_length=255, unique=True)
    created_at = models.DateTimeField(auto_now_add=True) ,