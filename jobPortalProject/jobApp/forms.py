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


class jobPostForm(forms.ModelForm):
    class Meta:
        model = jobPostModel
        fields = '__all__'
        exclude =['posted_by', 'is_published']
        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'})
        }


class jobApplicantForm(forms.ModelForm):
    class Meta:
        model = jobApplicantModel
        fields = '__all__'
        exclude = ['applicant', 'status', 'job']