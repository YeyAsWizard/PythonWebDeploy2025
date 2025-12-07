from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *

from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login as auth_login

from django.core.files.storage import FileSystemStorage

from django.core.paginator import Paginator



# Create your views here.

def home(request):
    assignment = Assignment.objects.order_by('-id')[:3] 
    context = {'pd': assignment}     
    return render(request,'myapp/home.html',context)

def assignment(request):
    allAssignment = Assignment.objects.all
    context = {'pd': allAssignment}     
    return render(request,'myapp/assignment.html',context)

def message(request):
    return render(request,'myapp/message.html')

def forum(request):
    return render(request,'myapp/forum.html')

def userProfile(request):
    context = {}
    userprofile = Profile.objects.get(user=request.user)
    context['profile'] = userprofile
    return render(request, 'myapp/profile.html', context)

def userLogin(request):
    context = {}

    if request.method == 'POST':
        data = request.POST.copy()
        username = data.get('username')
        password = data.get('password')

        try:
            user = authenticate(username=username, password=password)
            login(request, user)
            return redirect('home-page')
        except:
            context['message'] = "username or password is incorrect."
    return render(request, 'myapp/login.html', context)

def addAssign(request):
    context = {}
    context['users'] = User.objects.all

    if request.method == 'POST':
        data = request.POST.copy()
        title = data.get('title')
        description = data.get('description')
        assignedBy = data.get('assignedby')
        assignedTo = data.get('assignedto')
        contact = data.get('contact')
        new = Assignment()
        new.title = title
        new.description = description
        new.assignedBy = assignedBy
        new.assignedTo = assignedTo
        new.contact = contact
        new.complete = False

        if 'picture' in request.FILES:
            file_image = request.FILES['picture']
            file_image_name = file_image.name.replace(' ', '') # delete space in file name
            fs = FileSystemStorage(location='media/product')
            filename = fs.save(file_image_name, file_image)
            upload_file_url = fs.url(filename)
            print('Picture url: ', upload_file_url)
            new.picture = 'product' + upload_file_url[6:]

        new.save()
    return render(request, 'myapp/addAssign.html', context)

def actionPage(request, cid):
    # cid - contactlist ID
    context = {}
    assign = Assignment.objects.get(id=cid)
    context['assign'] = assign

    try:
        action = Action.objects.get(Assignment=assign)
        context['action'] = action
    except:
        pass

    if request.method == 'POST':
        data = request.POST.copy()
        actiondetail = data.get('actiondetail')
        if 'delete' in data:
            assign.delete()
            return redirect('assignment-page')
        elif 'complete' in data:
            assign.complete = True
            assign.save()
            return redirect('assignment-page')
        elif 'notcomplete' in data:
            assign.complete = False
            assign.save()
            return redirect('assignment-page')

    return render(request, 'myapp/action.html', context)

def create_admin(request):
    """
    Public setup endpoint: allow anyone to create an admin account.
    """
    context = {}

    if request.method == 'POST':
        data = request.POST
        username = (data.get('username') or '').strip()
        email = (data.get('email') or '').strip()
        password = data.get('password')
        password2 = data.get('password2')
        first_name = (data.get('first_name') or '').strip()
        last_name = (data.get('last_name') or '').strip()

        if not username or not password:
            context['message'] = "Username and password are required."
        elif password != password2:
            context['message'] = "Passwords do not match."
        elif User.objects.filter(username=username).exists():
            context['message'] = "Username already exists."
        else:
            # create user and admin profile
            user = User.objects.create_user(username=username, email=email, password=password)
            user.first_name = first_name
            user.last_name = last_name
            user.save()

            Profile.objects.create(user=user, usertype='admin')
            context['message'] = "Admin account created successfully."
            # log them in
            auth_login(request, user)

    return render(request, 'myapp/create_admin.html', context)


def create_user(request):
    """
    User creation endpoint: allow anyone to create users (any role).
    """
    context = {}

    if request.method == 'POST':
        data = request.POST
        username = (data.get('username') or '').strip()
        email = (data.get('email') or '').strip()
        password = data.get('password')
        password2 = data.get('password2')
        usertype = (data.get('usertype') or 'employee').strip()
        first_name = (data.get('first_name') or '').strip()
        last_name = (data.get('last_name') or '').strip()

        if not username or not password:
            context['message'] = "Username and password are required."
        elif password != password2:
            context['message'] = "Passwords do not match."
        elif User.objects.filter(username=username).exists():
            context['message'] = "Username already exists."
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            user.first_name = first_name
            user.last_name = last_name
            user.save()

            Profile.objects.create(user=user, usertype=usertype)
            context['message'] = "User created successfully."

    context['admin_exists'] = Profile.objects.filter(usertype__iexact='admin').exists()
    return render(request, 'myapp/create_user.html', context)

def handler404(request, exception):
    return render(request, 'myapp/404errorPage.html')