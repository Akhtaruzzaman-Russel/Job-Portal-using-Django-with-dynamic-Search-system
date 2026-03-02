from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate , update_session_auth_hash 
from django.contrib.auth.decorators import login_required

from django.db.models import Q

from jobApp.forms import *

from .models import *

# Create your views here.

def register_page(req):
    if req.method == "POST":
        display_name=req.POST.get("display_name")
        Username=req.POST.get("Username")
        Email=req.POST.get("Email")
        Password=req.POST.get("Password")
        confirm_password=req.POST.get("confirm_password")
        user_type=req.POST.get("user_type")

        exist_user=AuthUserModel.objects.filter(username=Username).exists()

        if exist_user:
            messages.warning(req, "User Already Exist")
            return redirect("register_page")
        
        if Password == confirm_password:
            User= AuthUserModel.objects.create_user(
                display_name=display_name, 
                username=Username,
                email=Email,
                password=Password,
                user_type=user_type
            )

            if User:
                if user_type == "Recruiters":
                    RecruitersProfileModel.objects.create(
                        recruiter = User
                    )
                else:
                    JobseekerProfileModel.objects.create(
                        seeker=User 
                    )
            messages.success(req ,"Account Create Success")
            return redirect("login_page") 
        else:
            messages.warning(req, "Password not Match")
            return redirect("register_page")


    return render(req, "register.html")



def login_page(req):
    if req.method == "POST":
        Username=req.POST.get("Username")
        Password=req.POST.get("Password")

        User = authenticate(req, username=Username, password=Password)

        if User:
            login(req, User)
            messages.success(req, "Login Success")
            return redirect("Dashboard_page")
        else:
            messages.warning(req, "Credential not Match")
            return redirect("login_page")

    return render(req, "login.html")



@login_required
def Logout(req):
    logout(req)
    messages.success(req, "Logout Success")

    return redirect("login_page")


@login_required
def Dashboard_page(req):


    return render(req, "dashboard.html")


@login_required
def profile_page(req):
    

    return render(req, "profile.html")


@login_required
def update_profile(req):
    current_user = req.user
    if current_user.user_type == "Recruiters":
        recrutr_data=RecruitersProfileModel.objects.get(recruiter=current_user)

        if req.method == "POST":
            info_form_data=RecruitersProfileForm(req.POST, req.FILES, instance=recrutr_data)
            if info_form_data.is_valid():
                info_form_data.save()
                messages.success(req, "Profile Updated Successfully")
                return redirect("profile_page")
            
        info_form_data=RecruitersProfileForm(instance=recrutr_data)
        
    else:
        seeker_data=JobseekerProfileModel.objects.get(seeker=current_user)
        if req.method == "POST":
            info_form_data=JobseekerProfileForm(req.POST, req.FILES, instance=seeker_data)
            if info_form_data.is_valid():
                info_form_data.save()
                messages.success(req, "Profile Updated Successfully")
                return redirect("profile_page")

        info_form_data=JobseekerProfileForm(instance=seeker_data)

    context ={
        'info_form_data':info_form_data
    }

    return render(req, "update_profile.html", context)


@login_required
def add_category(req):


    if req.method == "POST":
        category_name = req.POST.get("category_name")
        description = req.POST.get("description")

        if category_name:
            jobCategoryModel.objects.create(
                category_name=category_name,
                description=description
            )
            messages.success(req, "Category Added Successfully")
            return redirect("category_list")
        else:
            messages.warning(req, "Category Name Required")

    return render(req, "add_category.html")



def category_list(req):
    categories = jobCategoryModel.objects.all().order_by("-id")

    context={
        'categories': categories
    }

    return render(req, "category_list.html", context)



@login_required
def job_post(req):
    current_user=req.user.recruiter_profile

    if req.method == "POST":
        job_form_data=jobPostForm(req.POST)
        if job_form_data.is_valid():
            job_form_data=job_form_data.save(commit=False)
            job_form_data.posted_by = current_user
            job_form_data.is_published = True
            job_form_data.save()
            messages.success(req, "Job Added Successfully")
            return redirect("job_list")


    job_form_data=jobPostForm()

    context = {
        'job_form_data':job_form_data
    }


    return render(req, "post_job.html", context)



@login_required
def job_list(req):
    current_user=req.user
    User_type=current_user.user_type
    if User_type == "Recruiters":
        job_data=jobPostModel.objects.filter(posted_by=current_user.recruiter_profile)

    else:

        job_data=jobPostModel.objects.all()

    context={
        'job_data':job_data
    }

    return render(req, "job_list.html", context)


@login_required
def edit_job(req, job_id):
    job_data = jobPostModel.objects.get(id=job_id)

    if job_data.posted_by.recruiter != req.user:
        return redirect("Dashboard_page")

    if req.method == "POST":
        job_form_data = jobPostForm(req.POST, instance=job_data)
        if job_form_data.is_valid():
            job_form_data.save()
            messages.success(req, "Job Updated Successfully")
            return redirect("job_list")

    job_form_data = jobPostForm(instance=job_data)

    return render(req, "edit_job.html", {"job_form_data": job_form_data})


@login_required
def delete_job(req, job_id):
    job_data = jobPostModel.objects.get(id=job_id)

    if job_data.posted_by.recruiter != req.user:
        return redirect("Dashboard_page")

    job_data.delete()
    messages.success(req, "Job Deleted Successfully")

    return redirect("job_list")


@login_required
def apply_job(req, job_id):
    current_user = req.user
    job_data = jobPostModel.objects.get(id=job_id)

    # Prevent duplicate apply
    already_applied = jobApplicantModel.objects.filter(
        applicant=current_user,
        job=job_data
    ).exists()

    if already_applied:
        messages.warning(req, "You already applied for this job")
        return redirect("job_list")

    if req.method == "POST":
        apply_form = jobApplicantForm(req.POST, req.FILES)
        if apply_form.is_valid():
            apply_form = apply_form.save(commit=False)
            apply_form.status = 'Pending'
            apply_form.applicant = current_user
            apply_form.job = job_data
            apply_form.save()
            messages.success(req, "Job Applied Successfully")
            return redirect("applied_job_list")

    apply_form = jobApplicantForm()

    context = {
        'apply_form': apply_form,
        'job_data': job_data
    }

    return render(req, "apply_job.html", context)




@login_required
def applied_job_list(req):
    current_user = req.user

    applied_jobs = jobApplicantModel.objects.filter(applicant=current_user).order_by("-id")
        
    context = {
        "applied_jobs": applied_jobs
    }

    return render(req, "applied_job_list.html", context)



# Search Method 

def job_search(req):
    query_keyword = req.GET.get("query_keyword")

    job_data = jobPostModel.objects.all()

    if query_keyword:
        job_data = job_data.filter(
            Q(title__icontains=query_keyword) |
            Q(job_type__icontains=query_keyword) |
            Q(skill_set__icontains=query_keyword) |
            Q(category__category_name__icontains=query_keyword)
        )

        if not job_data.exists():
            messages.warning(req, "Result Not Found")

    context = {
        "job_data": job_data
    }

    return render(req, "job_list.html", context)

# def job_search(req):
#     if req.method == "GET":
#         query_keyword=req.GET.get("query_keyword")

#         job_data=jobPostModel.objects.filter(
#             Q(title__icontains = query_keyword) |
#             Q(job_type__icontains = query_keyword) |
#             Q(category__icontains = query_keyword)
#         )

#     context={
#         'job_data':job_data
#     }

#     return render(req, "job_list.html", context)

@login_required
def applicants_list(req, job_id):
    job_data = jobPostModel.objects.get(id = job_id)
    applicants_data=jobApplicantModel.objects.filter(job = job_data)

    context={
        'applicants_data':applicants_data,
        'job_data':job_data
    }

    return render(req, "applicants_list.html", context)


@login_required
def recruiter_applicants(req):
    if req.user.user_type != "Recruiters":
        return redirect("Dashboard_page")

    recruiter_profile = req.user.recruiter_profile

    applications = jobApplicantModel.objects.filter(
        job__posted_by=recruiter_profile
    ).order_by("-id")

    context = {
        "applications": applications
    }

    return render(req, "recruiter_applicants.html", context)

@login_required
def change_status(req, app_id, status):
    application = jobApplicantModel.objects.get(id=app_id)

    # Security check
    if application.job.posted_by.recruiter != req.user:
        return redirect("Dashboard_page")

    application.status = status
    application.save()

    messages.success(req, "Status Updated Successfully")
    return redirect("recruiter_applicants")

@login_required
def withdraw_application(req, app_id):
    application = jobApplicantModel.objects.get(id=app_id)

    if application.applicant != req.user:
        return redirect("Dashboard_page")

    application.delete()
    messages.success(req, "Application Withdrawn Successfully")
    return redirect("applied_job_list")

@login_required
def skill_match(req):

    user_skills = req.user.jobseeker_profile.skill_set
    seeker_skill=[]
    # print("User Skill:", user_skills)
    for skills in user_skills.split():
        clean_skill = skills.strip()
        seeker_skill.append(clean_skill)

    query = Q()


    for skills in seeker_skill:
        query |= Q(skill_set__icontains=skills)

        job_data=jobPostModel.objects.filter(query).distinct()
        
    context={
        'job_data':job_data
    }


    return render(req, "skill_match.html", context)


@login_required
def admin_dashboard(req):

    total_users = AuthUserModel.objects.count()
    total_recruiters = AuthUserModel.objects.filter(user_type="Recruiters").count()
    total_jobseekers = AuthUserModel.objects.filter(user_type="Jobseeker").count()
    total_jobs = jobPostModel.objects.count()
    total_applications = jobApplicantModel.objects.count()

    context = {
        "total_users": total_users,
        "total_recruiters": total_recruiters,
        "total_jobseekers": total_jobseekers,
        "total_jobs": total_jobs,
        "total_applications": total_applications,
    }

    return render(req, "admin_dashboard.html", context)