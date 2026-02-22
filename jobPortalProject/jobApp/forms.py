from django import forms
from .models import *


class RecruitersProfileForm(forms.ModelForm):
    class Meta:
        model = RecruitersProfileModel
        fields = '__all__'
        exclude = ['recruiter']


class JobseekerProfileForm(forms.ModelForm):
    class Meta:
        model = JobseekerProfileModel
        fields = '__all__'
        exclude = ['seeker']