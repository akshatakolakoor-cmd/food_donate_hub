from django.db import models

class Donation(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
    ]
    
    food = models.CharField(max_length=200)
    qty = models.CharField(max_length=100)
    time = models.DateTimeField()
    location = models.CharField(max_length=300)
    image = models.ImageField(upload_to='food/')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.food} - {self.location}"
