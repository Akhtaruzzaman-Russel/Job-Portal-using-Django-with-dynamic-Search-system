from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, logout, authenticate , update_session_auth_hash 
from django.contrib.auth.decorators import login_required

from .forms import *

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




def Logout(req):
    logout(req)
    messages.success(req, "Logout Success")

    return redirect("login_page")


@login_required
def Dashboard_page(req):


    return render(req, "dashboard.html")



def profile_page(req):
    

    return render(req, "profile.html")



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
