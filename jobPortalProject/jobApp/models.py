from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class AuthUserModel(AbstractUser):
    USER_TYPES=[
        ('Recruiters', 'Recruiters'),
        ('Jobseeker', 'Jobseeker'),
    ]

    display_name=models.CharField(max_length=100, null=True)
    user_type=models.CharField(choices=USER_TYPES, max_length=50, null=True)

    def __str__(self):
        return f'{self.display_name}-{self.user_type}'


class RecruitersProfileModel(models.Model):
    recruiter=models.OneToOneField(AuthUserModel, on_delete=models.CASCADE, null=True, related_name='recruiter_profile')
    company_name=models.CharField(max_length=100, null=True)
    address=models.CharField(max_length=200, null=True)
    description=models.TextField(null=True)
    image=models.ImageField(upload_to='Media/', null=True)

    def __str__(self):
        return f'{self.company_name}'
    

class JobseekerProfileModel(models.Model):
    seeker=models.OneToOneField(AuthUserModel, on_delete=models.CASCADE, null=True, related_name='jobseeker_profile')
    skill_set=models.TextField( null=True)
    resume=models.FileField(upload_to='Media/Resume/', null=True)
    bio = models.TextField(blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    linkedin_url = models.URLField(max_length=200, blank=True, null=True)
    portfolio_url = models.URLField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f'{self.seeker.display_name}'
    
class jobCategoryModel(models.Model):
    category_name=models.CharField(max_length=100, null=True)
    description=models.TextField(null=True)

    def __str__(self):
        return f'{self.category_name}'
    

class jobPostModel(models.Model):
    JOB_TYPE_CHOICES= [
        ('Full_Time', 'Full Time'),
        ('Part_Time', 'Part Time'),
        ('Internship', 'Internship'),
        ('Remote', 'Remote'),
    ]

    posted_by=models.ForeignKey(RecruitersProfileModel, on_delete=models.CASCADE, null=True, related_name='job_posts')
    job_type=models.CharField(choices=JOB_TYPE_CHOICES, max_length=20, null=True)
    title=models.CharField(max_length=200, null=True)
    openings=models.PositiveIntegerField(null=True)
    category=models.ForeignKey(jobCategoryModel, on_delete=models.CASCADE, null=True, related_name='job_category')
    job_description=models.TextField(null=True)
    salary=models.DecimalField(max_digits=10, decimal_places=2, null=True)
    skill_set=models.TextField(null=True)
    is_published=models.BooleanField(default=True, null=True)
    deadline=models.DateField(null=True)
    posted_at=models.DateField(auto_now_add=True)


class jobApplicantModel(models.Model):
    STATUS=[
        ('Pending', 'Pending'),
        ('Shortlisted', 'Shortlisted'),
        ('Confirmed', 'Confirmed'),
        ('Rejected', 'Rejected'),
    ]
    status=models.CharField(choices=STATUS, max_length=20, null=True)
    applicant=models.ForeignKey(AuthUserModel, on_delete=models.CASCADE, null=True, related_name='applicant_job')
    job=models.ForeignKey(jobPostModel, on_delete=models.CASCADE, null=True, related_name='applied_job')
    resume=models.FileField(upload_to='Media/Resume/', null=True)
    year_of_experience=models.PositiveIntegerField(null=True)
    applied_at=models.DateField(auto_now_add=True, null=True)

    def __str__(self):
        return f'{self.applicant.display_name}-{self.job.title}' 

