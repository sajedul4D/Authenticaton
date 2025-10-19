
from django.urls import path
from .import views
urlpatterns = [
    path('',views.home,name='homepage'),
    path('sign/',views.sign_user,name='sign'),
    path('login/',views.login_user,name='login'),
    path('logout/',views.logOutUser,name='logout'),
    path('passChange',views.change_pass,name='changePass'),
    path('passChange2',views.change_pass2,name='passChange2'),
    path('profile/',views.user_profile,name='profile'),
    path('userChange/',views.changeUserData,name='userChange')
   
]