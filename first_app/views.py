from django.shortcuts import render,redirect
from .forms import Register,User_change
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm,PasswordChangeForm,SetPasswordForm
from django.contrib.auth import authenticate,login,logout,update_session_auth_hash
# Create your views here.

def home(request):
    return render(request,'home.html')



def sign_user(request):
    if not request.user.is_authenticated:
        if request.method=='POST':
            form=Register(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request,'successFully create a user acount')
        else:
            form=Register()  
        return render(request,'signup.html',{'form':form}) 
    else:
        return redirect('homepage')         


def login_user(request):
    if not request.user.is_authenticated:
        if request.method=="POST":
            form=AuthenticationForm(request=request,data=request.POST)
            if form.is_valid():
                name=form.cleaned_data['username']
                Pass_user=form.cleaned_data['password']
                user=authenticate(username=name,password=Pass_user)
                if user is not None:
                    login(request,user)
                    return redirect('profile')
        else:
            form=AuthenticationForm()  
        return render(request,'login.html',{'form':form})  
    else:
        return redirect('profile')
    
def user_profile(request):
    if request.user.is_authenticated:
        if request.method=="POST":
            form=User_change(request.POST , instance=request.user)
            if form.is_valid():
                form.save()
                messages.success(request,'SuccessFully update User Data') 
        else:
            form=User_change( instance=request.user) 
        return render(request,'profile.html',{'form':form}) 
    else:
        return redirect('sign') 


def logOutUser(request):
    logout(request)
    return redirect('login')




def change_pass(request):
    if request.user.is_authenticated:
        if request.method=="POST":
            form=PasswordChangeForm(user=request.user,data=request.POST)
            if form.is_valid():
                form.save()
                update_session_auth_hash(request,form.user)
                return redirect('profile')
        else:
            form=PasswordChangeForm(user=request.user)   
        return render(request,'passChange.html',{'form':form})  

    else:
        return redirect('login')   
    

def change_pass2(request):
    if request.user.is_authenticated:
        if request.method=="POST":
            form=SetPasswordForm(user=request.user,data=request.POST)
            if form.is_valid():
                form.save()
                update_session_auth_hash(request,form.user)
                return redirect('profile')
        else:
            form=SetPasswordForm(user=request.user)   
        return render(request,'passChange.html',{'form':form})  

    else:
        return redirect('login')
    



def changeUserData(request):
    if request.user.is_authenticated:
        if request.method=="POST":
            form=User_change(request.POST, instance=request.user)
            if form.is_valid():
                form.save()
                messages.success(request,'Successfully update User Data') 
        else:
            form=User_change(instance=request.user) 
        return render(request,'profile.html',{'form':form}) 
    else:
        return redirect('sign')            

             