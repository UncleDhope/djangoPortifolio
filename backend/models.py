from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify
from django.core.validators import URLValidator, MinLengthValidator, MaxLengthValidator
from django.core.exceptions import ValidationError
import os

# Create your models here.

# validating image thumbnail
def validate_image_size(file):
     # validating image file to 5MB
    max_size_mb = 5
    valid_mime_types = ['image/jpeg', 'image/jpg', 'image/gif']
    if file.size > max_size_mb * 1024 * 1024:
        raise ValidationError(f"Image size must be less than {max_size_mb}MB")
    if file.content_type not in valid_mime_types:
        raise ValidationError("Only JPEG, PNG, or GIF images are allowed")


# category class
class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, validators=[MinLengthValidator(2, "Category name must be at least 2 characters"), MaxLengthValidator(100, "Category name must not exceed 100 characters")])
    slug = models.SlugField(max_length=100, unique=True, blank=True)

    # linking to the admin
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    # string representation of an object to the super admin
    def __str__(self):
        return self.name

    #plural for categories
    class Meta:
        verbose_name_plural = "Categories"


# project class
class Project(models.Model):
    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
        ('archived', 'Archived'),
    )

    project_name = models.CharField(max_length=200, unique=True, validators=[MinLengthValidator(3, "Project name must be atleast 3 characters"), MaxLengthValidator(200, "Project name cannot exceed 200 characters")])
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    project_description = models.TextField(validators=[MinLengthValidator(10, "Description must be at least 10 characters"), MaxLengthValidator(2000, "Description cannot exceed 2000 characters")])
    project_thumbnail = models.ImageField(upload_to='media/%Y/%m/%d/', blank=True, null=True, validators=[validate_image_size])
    project_link = models.URLField(blank=True, validators=[URLValidator(message="Enter a valid URL e.g https://example.com")])
    project_category = models.ManyToManyField(Category, related_name='projects', blank=True) #related name - Avoids conflicts when you have multiple relationships to the same model
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='projects', editable=False)

    # saving to the admin
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.project_name)
        if not self.created_by and hasattr(self, 'user'):
            self.created_by = self.user
        super().save(*args, **kwargs)

    # Custom Validation of a project status
    def clean(self):
        if self.is_featured and self.status != 'published':
            raise ValidationError("Only published projects can be featured")

    def __str__(self):
        return self.project_name