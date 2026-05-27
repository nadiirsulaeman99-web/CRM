from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import Register, LoginForm, CreateRecord, UpdateRecord
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Record
import logging


def home(request):
    return render(request, 'pages/home.html')


@login_required(login_url='login')
def Dashboard(request):
    all_clints= Record.objects.all().order_by('id')
    context = {'all_data':all_clints}
    return render(request, 'pages/Dashboard.html', context )


@login_required(login_url='login')
def create_record(request):
    if request.method == 'POST':
        form = CreateRecord(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, ('New Data-Records Success fully...'))
            return redirect('Dashboard')
    else:
        form = CreateRecord()
    context= {'form':form}
    return render(request, 'pages/record.html', context )

looger = logging.getLogger("__name__")
@login_required(login_url='login')
def search(request):
    query = request.GET.get('query')
    if not query:
        return redirect('Dashboard')
    results = []
    try:
        results = Record.objects.filter(Q(first_name__icontains=query) | Q(phone__icontains=query))
    except Exception as e:
        looger.error('Error during search: %s', e)

    context = {'results':results, 'query':query}
    return render(request, 'pages/search.html', context )


def page404(request, exception):
    # return HttpResponse("Halkan waa bogga 404 ee rasmiga ah!", status=404)
    return render(request, 'page404.html' ,  status=404)


# CRUD

def view_record(request, id):
    one_clint = get_object_or_404(Record, id=id)
    context = {'record':one_clint}
    return render(request, 'pages/view-record.html', context )


@login_required(login_url='login')
def delete_record(request, id ):
    record = get_object_or_404(Record, id=id)
    record.delete()
    messages.success(request, ('Record is deleted...'))
    return redirect('Dashboard')


@login_required(login_url='login')
def update_record(request, id):
    record = get_object_or_404(Record, id=id)
    if request.method == 'POST':
        form = UpdateRecord(request.POST, instance=record)
        if form.is_valid():
            form.save()
            messages.success(request, ('Record is updated...'))
            return redirect('Dashboard')

    form = UpdateRecord(instance=record)
    context = {'form':form}
    return render(request, 'pages/update-record.html', context)



# Register | Login | Logout 

def register_views(request):
    if request.method == 'POST':
        form = Register(request.POST)
        if form:
            if form.is_valid():
                form.save()
                # User Authentication
                username = form.cleaned_data['username']
                password = form.cleaned_data['password1']
                user = authenticate(request, username=username, password=password)
                if user is not None:
                    login(request, user)
                    messages.success(request, ('You Have Registered Success fully...'))
                    return redirect('Dashboard')
                else:
                    messages.success(request, ('Whoops!!! There was a Problem Registering, pleas try again...'))
                    return redirect('register')
    else:
        form = Register()
    context = {'form':form}
    return render(request, 'pages/register.html', context )

            
def login_views(request):
    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = request.POST.get('username')
            password = request.POST.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, ('You Have login Success fully...'))
                return redirect('Dashboard')
            else:
                messages.success(request, ('Whoops!!! There was a error, pleas try again...'))
                return redirect('login')
    else:
        form = LoginForm()
    context = {'form':form}
    return render(request, 'pages/login.html', context )


def logout_views(request):
    logout(request)
    return redirect('home')


