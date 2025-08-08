from django import forms
from .models import Project, Category


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['project_name', 'project_description', 'project_link', 'project_category', 'project_thumbnail']
        widgets = {
            'project_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Project Name..',
                'id': 'projectName'
            }),
            'project_description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Project Description ..',
                'id': 'projectDescription',
                'style': 'height: 100px'
            }),
            'project_link': forms.URLInput(attrs={
                'class': 'form-control',
                'placeholder': 'Project Link ..',
                'id': 'projectLink'
            }),
            'project_category': forms.SelectMultiple(attrs={
                'class': 'form-select',
                'id': 'projectCategory'
            }),
            'project_thumbnail': forms.FileInput(attrs={
                'class': 'form-control',
                'id': 'projectThumbnail'
            }),
        }

        labels = {
            'project_name': 'Project Name',
            'project_description': 'Project Description',
            'project_link': 'Project Link',
            'project_category': 'Project Category',
            'project_thumbnail': 'Project Thumbnail',
        }

    # validating and cleaning the link
    def clean_project_link(self):
        project_link = self.cleaned_data.get('project_link')
        if not project_link:
            raise forms.ValidationError("At least a project link is required")
        return project_link

    # validating and cleansing the thumbnail
    def clean_project_thumbnail(self):
        thumbnail = self.cleaned_data.get('project_thumbnail')
        if thumbnail:
            if thumbnail.size > 5 * 1024 * 1024:
                raise forms.ValidationError("Image size must be less than 5MB")
            valid_mime_types = ['image/jpeg', 'image/png', 'image/gif']
            if thumbnail.content_type not in valid_mime_types:
                raise forms.ValidationError("Only JPEG, PNG or GIF images are allowed")
            return thumbnail
