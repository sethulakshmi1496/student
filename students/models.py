from django.db import models


class Student(models.Model):
    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('enrolled', 'Enrolled'),
        ('dropped', 'Dropped'),
    ]

    COURSE_CHOICES = [
        ('python', 'Python'),
        ('web_dev', 'Web Development'),
        ('data_science', 'Data Science'),
        ('machine_learning', 'Machine Learning'),
        ('cyber_security', 'Cyber Security'),
        ('cloud_computing', 'Cloud Computing'),
        ('mobile_dev', 'Mobile Development'),
        ('other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    course_interest = models.CharField(max_length=50, choices=COURSE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} ({self.email})"
