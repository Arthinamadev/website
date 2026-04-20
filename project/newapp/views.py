from django.shortcuts import render,redirect
from .models import add


# Create your views here.
def index(request):
     return render(request,'index.html')
def table(request):
     return render(request,'table.html')
def form(request):
     return render(request,'form.html')
def addrec(request):
     x=request.POST['name']
     y=request.POST['email']
     z=request.POST['phone']
     v=request.POST['service']
     u=request.POST['date']
     mem=add(name=x,email=y,phone=z,service=v,date=u)
     mem.save()
     return redirect("showdata")
def showdata(request):
    mem = add.objects.all()
    return render(request, 'table.html', {'mem': mem})
def about(request):
     return render(request,'about.html')
def service(request):
     return render(request,'service.html')
def contact(request):
    return render(request, 'contact.html')
def update(request, id):
    mem = add.objects.get(id=id)
    return render(request, 'update.html', {'mem': mem})
def uprec(request,id):
     x=request.POST['name']
     y=request.POST['email']
     z=request.POST['phone']
     v=request.POST['service']
     u=request.POST['date']
     mem=add.objects.get(id=id)
     mem.name=x
     mem.email=y
     mem.phone=z
     mem.service=v
     mem.date=u
     mem.save()
     return redirect('index')

def delete(request,id):
     mem=add.objects.get(id=id)
     mem.delete()
     return redirect('showdata')

def login(request):
    return render(request, 'login.html')

def login_logic(request):
    if request.method == "POST":
        name = request.POST.get('name')   
        email = request.POST.get('email') 


        # Check if member exists
        try:
            mem = add.objects.get(name=name, email=email)

            # store session
            request.session['add_id'] = mem.id
            request.session['add_name'] = mem.name

            return redirect("/dashboard")

        except add.DoesNotExist:
            # handle case when member not found
            return render(request, "login.html", {"msg": "Member not found. Please try again."})
def signout(request):
    request.session.flush()   # clear session
    return redirect("login")      # go to index page



def dashboard(request):
    return render(request,'dashboard.html')