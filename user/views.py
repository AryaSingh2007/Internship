from django.shortcuts import render
from . models import*
from django.http import HttpResponse

# Create your views here.
def index(request):
    return render(request,"index.html")

def about(request):
    return render(request,"about.html")

def inter(request):

    data = internship.objects.all()
    cat = category.objects.all()

    category_id = request.GET.get("category")

    if category_id:
        data = internship.objects.filter(category_id=category_id)

    mydict = {
        "getdata": data,
        "getcategory": cat
    }

    return render(request,"internship_list.html", mydict)
   
def jobs(request):
    data=job.objects.all()
    mydict={"getdata":data}
    return render(request,"job_list.html",mydict)

def comp(request):
    data=company.objects.all()
    mydict={"getdata":data}
    return render(request,"company_dashboard.html",mydict)

def contact(request):
    return render(request,"contact.html")

def login(request):
    if request.method=="POST":
        email=request.POST.get("email")
        password=request.POST.get("password")
        x=registration.objects.all().filter(email=email,password=password).first()
        if x:
            request.session["email"]=str(x.email)
            request.session["uname"]=str(x.name)
            request.session["upic"]=str(x.profile_photo)
            request.session["uphone"]=str(x.phone)
            request.session["uemail"]=str(x.email)
            request.session["uaddress"]=str(x.address)
            # request.session["cartitems"]=str(x.profile_picture)
            # ccount=tbl_cart.objects.all().filter(userid=Email).count()
            # request.session["cartitems"]=ccount
            return HttpResponse("<script>alert('You are login successfully');location.href='http://127.0.0.1:8000/'</script>")
        else:
            return render(request,"login.html",{"msg":"Your Email id or password is incorrect"})
    return render(request,"login.html")

def register(request):
    if request.method=="POST":
        name=request.POST.get("name")
        email=request.POST.get("email")
        password=request.POST.get("password")
        image=request.FILES["pic"]
        address=request.POST.get("address")
        x=registration.objects.all().filter(email=email).count()
        # 
        if x==0:
           registration.objects.create(name=name,email=email,profile_photo=image,password=password,address=address).save()
           return HttpResponse("<script>alert('You are register successfully');location.href='http://127.0.0.1:8000/'</script>")
        else:
            return HttpResponse("<script>alert('You are already registered');location.href='http://127.0.0.1:8000/'</script>")
   
    return render(request,"registration.html")

def student(request):
    return render(request,"student_dashboard.html")

def inter_data(request):
    return render(request , "inter_form.html")