from django.shortcuts import render

# Create your views here.



def admin(request):
    return render(request,'temp/admin.html')

def consult(request):
    return render(request,'temp/consultant.html')

def home(request):
    return render(request,'temp/home.html')

def client(request):
    return render(request,'temp/user.html')

def adminbase(request):
    return render(request,'temp/adminbase.html')

def homebase(request):
    return render(request,'temp/homebase.html')

def clientbase(request):
    return render(request,'temp/userbase.html')

def consultantbase(request):
    return render(request,'temp/consultantbase.html')

def free(request):
    return render(request,'temp/freeuser.html')

def freebase(request):
    return render(request,'temp/freeuserbase.html')