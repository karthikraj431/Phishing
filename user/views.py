from django.core.files.storage import FileSystemStorage
from django.shortcuts import render
from user.models import User
from login.models import Login
from django.core.files.storage import FileSystemStorage
# Create your views here.


def user(request):
    if request.method == "POST":
        obj=User()
        obj.username=request.POST.get('user')
        obj.password=request.POST.get('pass')
        obj.name=request.POST.get('name')
        obj.dob=request.POST.get('dob')
        obj.phone_no=request.POST.get('phone')
        obj.email=request.POST.get('email')
        my_file = request.FILES['photo']
        fs = FileSystemStorage()
        fs.save(my_file.name, my_file)
        obj.photo = my_file.name
        obj.result="pending"
        obj.save()



    return render(request,'user/user.html')




def manuser(request):
    obj = User.objects.all()
    context = {
        'ab': obj
    }
    return render(request,'user/manageuseradmin.html',context)

def approve(request,idd):
    obj=User.objects.get(user_id=idd)
    obj.result="Approved"
    obj.save()
    ob = Login()
    ob.username = obj.username
    ob.password = obj.password
    ob.type = "user"
    ob.uid = obj.user_id
    ob.save()
    return manuser(request)


def reject(request,idd):
    obj=User.objects.get(user_id=idd)
    obj.result="Reject"
    obj.save()
    return manuser(request)