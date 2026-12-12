from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.hashers import make_password
from django.contrib.auth.hashers import check_password
from .models import Company,Internship
from .forms import InternshipForm

# Create your views here.

def company_register(request):
    if request.method == 'POST':
        company_name = request.POST.get('company_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        website = request.POST.get('website')
        address = request.POST.get('address')
        description = request.POST.get('description')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')  
        if password != confirm_password:
            return render(request,'company/register.html',{'error':'Password and confirm password do not match'})
        if len(password)<8:
            return render(request,'company/register.html',{'error':'Password must be atleast 8 characters!'})
        if Company.objects.filter(email=email).exists():
            return render(request,'company/register.html',{'error':'This email is already registered'})
        Company.objects.create(
            company_name=company_name,
            email=email,
            phone=phone,website=website,
            address=address,
            description=description,
            password=make_password(password),
               status='Approved'
        )
        return render(request,'company/register.html',{'success':'Company registerd successfully!Wait for admin approval'})
    return render(request,'company/register.html')

#Company Login

def company_login(request):

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            company = Company.objects.get(email=email)

        except Company.DoesNotExist:
            return render(request, 'company/login.html', {
                'error': 'Company email is not registered!'
            })

        if check_password(password, company.password):

            # Admin approval checking
            if company.status == 'Approved':

                request.session['company_id'] = company.id
                request.session['company_name'] = company.company_name

                return redirect('company_dashboard')

            else:
                return render(request, 'company/login.html', {
                    'error': 'Your account is not approved by Admin yet!'
                })

        else:
            return render(request, 'company/login.html', {
                'error': 'Incorrect password!'
            })

    return render(request, 'company/login.html')

#Company Dashboard

def company_dashboard(request):

    if 'company_id' not in request.session:
        return redirect('company_login')

    company = get_object_or_404(
        Company,
        id=request.session['company_id']
    )

    if company.status != 'Approved':
        return redirect('company_login')

    # Total internships
    total_internships = Internship.objects.filter(
        company=company
    ).count()

    # Approved internships
    approved_internships = Internship.objects.filter(
        company=company,
        status='Approved'
    ).count()

    # Pending internships
    pending_internships = Internship.objects.filter(
        company=company,
        status='Pending'
    ).count()

    # Recent internships
    recent_internships = Internship.objects.filter(
        company=company
    ).order_by('-created_at')[:5]

    context = {
        'company': company,
        'total_internships': total_internships,
        'approved_internships': approved_internships,
        'pending_internships': pending_internships,
        'recent_internships': recent_internships,
    }

    return render(
        request,
        'company/dashboard.html',
        context
    )

#Company Logout

def company_logout(request):
    request.session.flush()
    return redirect('company_login')

#Posting Internship

def post_internship(request):

    if 'company_id' not in request.session:
        return redirect('company_login')

    company = Company.objects.get(
        id=request.session['company_id']
    )

    if company.status != 'Approved':
        return redirect('company_login')

    if request.method == 'POST':

        form = InternshipForm(request.POST)

        if form.is_valid():

            internship = form.save(commit=False)

            internship.company = company
            internship.save()

            return render(request,
                'company/post_internship.html',
                {
                    'form': InternshipForm(),
                    'success': 'Internship posted successfully! Waiting for admin approval.'
                }
            )

    else:
        form = InternshipForm()

    return render(request,
        'company/post_internship.html',
        {'form': form}
    )

        

      




             


