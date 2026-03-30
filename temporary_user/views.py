from django.shortcuts import render,redirect
from temporary_user.models import TempUser
from assigned_works.models import AssignedWorks
from status.models import Status
from login.models import Login
from django.http import HttpResponse

# Create your views here.
def ttt(request):
    cc=request.POST.get('email')
    b=TempUser.objects.filter(email=cc).count()
    print(b)
    if b>3:
        return render(request, 'temporary_user/temp_trial.html')
    else:
        if request.method == "POST":
            obj = TempUser()
            obj.email = request.POST.get('email')
            obj.save()
            request.session["temp_id"] = obj.temp_id
            request.session["email"] = obj.email
            return redirect('/temp/ee/')
    return render(request,'temporary_user/temp_user.html')

def assigned(request):
    ss = request.session.get('email')
    b = AssignedWorks.objects.filter(temp_id=ss).count()
    if b>3:
        return render(request, 'temporary_user/temp_trial.html')
    else:

        if request.method == "POST":
            obj=AssignedWorks()
            obj.temp_id=ss
            obj.work=request.POST.get('work')
            obj.description=request.POST.get('des')
            obj.statuses='pending'
            obj.save()
    return render(request,'temporary_user/temp_work.html')


def statustemp(request):
    ss = request.session.get("email")
    if not ss:
        return redirect("temp_register")
    obj = AssignedWorks.objects.filter(temp_id=ss)
    context = {
        'ab': obj
    }
    return render(request,'temporary_user/temp_status.html',context)
