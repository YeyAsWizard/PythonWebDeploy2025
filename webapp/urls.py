from django.urls import path

from .views import *

urlpatterns = [
    path('', home, name='home-page'),
    path('assignment/', assignment, name='assignment-page'),
    path('message/', message, name='message-page'),
    path('forum/', forum, name='forum-page'),
    path('profile/', userProfile, name="profile-page"),
    path('addAssign/', addAssign, name="addassign-page"),
    path('action/<int:cid>/', actionPage, name="action-page"),
    path('createuser/', create_user, name="create-user"),
    path('create-admin/', create_admin, name="create-admin"),
    
]
