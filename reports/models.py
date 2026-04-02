from django.db import models
from django.contrib.auth.models import User
import uuid

class Report(models.Model):
    STATUS_CHOICES = [
        ('Submitted', 'Submitted'),
        ('Forwarded', 'Forwarded'),
        ('In Progress', 'In Progress'),
        ('Resolved', 'Resolved'),
    ]
    
    ISSUE_CHOICES = [
        ('Overflowing Bin', 'Overflowing Bin'),
        ('Spilled Bags', 'Spilled Bags'),
        ('Missed Collection', 'Missed Collection'),
        ('Illegal Dumping', 'Illegal Dumping'),
    ]
    
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    tracking_id = models.CharField(max_length=10, unique=True, editable=False)
    issue_type = models.CharField(max_length=50, choices=ISSUE_CHOICES)
    description = models.TextField()
    photo = models.ImageField(upload_to='reports/', blank=True, null=True)
    location = models.CharField(max_length=200)
    date_reported = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Submitted')
    
    def save(self, *args, **kwargs):
        if not self.tracking_id:
            self.tracking_id = f"WC-{uuid.uuid4().hex[:6].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"{self.tracking_id} - {self.issue_type}"