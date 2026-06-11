from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum

from .models import Doctor, Payment
from .forms import DoctorForm


# Authentication Views

def login_view(request):
    if request.method == "POST":
        uname = request.POST.get('username')
        pass1 = request.POST.get('password')

        user = authenticate(request, username=uname, password=pass1)

        if user is not None:
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('home')
        else:
            return render(request, 'login.html', {
                'error': 'Invalid Username or Password'
            })

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    messages.info(request, "You have logged out successfully.")
    return redirect('login')


# Dashboard and CRUD Views

@login_required(login_url='login')
def home(request):
    doctors = Doctor.objects.all()

    total_doctors = doctors.count()
    unique_specs = doctors.values('specialization').distinct().count()

    completed_payments = Payment.objects.filter(status='Completed')

    total_bookings = completed_payments.count()

    # total_revenue = completed_payments.aggregate(Sum('amount'))['amount__sum'] or 0

    result = completed_payments.aggregate(Sum('amount'))

    if result['amount__sum'] is None:
        total_revenue = 0
    else:
        total_revenue = result['amount__sum']
    
    context = {
        'doctors': doctors,
        'total_doctors': total_doctors,
        'unique_specs': unique_specs,
        'total_bookings': total_bookings,
        'total_revenue': total_revenue,
    }

    return render(request, 'doctor_home.html', context)


def profile(request):
    doctors = Doctor.objects.all()
    return render(request, 'profile.html', {'doctors': doctors})


def contact(request):
    return render(request, 'contact.html')


def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'doctor_list.html', {'doctors': doctors})


@login_required(login_url='login')
def insert_doctor(request):
    if request.method == "POST":
        form = DoctorForm(request.POST)

        if form.is_valid():
            doctor = form.save()
            messages.success(
                request,
                f"Doctor {doctor.dname} added successfully!"
            )
            return redirect('home')

        else:
            return render(
                request,
                'doctor_insert.html',
                {'form': form}
            )

    return render(
        request,
        'doctor_insert.html',
        {'form': DoctorForm()}
    )


@login_required(login_url='login')
def doctor_edit(request, id):
    doctor = Doctor.objects.get(id=id)

    form = DoctorForm(instance=doctor)

    return render(
        request,
        'doctor_edit.html',
        {
            'form': form,
            'doctor': doctor
        }
    )


@login_required(login_url='login')
def doctor_update(request, id):
    doctor = Doctor.objects.get(id=id)

    if request.method == "POST":
        form = DoctorForm(
            request.POST,
            instance=doctor
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                f"Doctor {doctor.dname} details updated!"
            )

            return redirect('home')

    else:
        form = DoctorForm(instance=doctor)

    return render(
        request,
        'doctor_edit.html',
        {
            'form': form,
            'doctor': doctor
        }
    )


@login_required(login_url='login')
def doctor_delete(request, id):
    doctor = Doctor.objects.get(id=id)

    if request.method == "POST":
        dname = doctor.dname

        doctor.delete()

        messages.warning(
            request,
            f"Doctor {dname} was deleted from the portal."
        )

        return redirect('home')

    return render(
        request,
        'doctor_delete.html',
        {
            'doctor': doctor
        }
    )


# Payment Views

@login_required(login_url='login')
def payment_checkout(request, doctor_id):
    doctor = Doctor.objects.get(id=doctor_id)

    fee = 500.00

    if request.method == "POST":
        patient_name = request.POST.get('patient_name')
        patient_email = request.POST.get('patient_email')

        payment_method = request.POST.get(
            'payment_method',
            'Card'
        )

        transaction_id = "TXN" + str(doctor.id)

        payment = Payment.objects.create(
            doctor=doctor,
            patient_name=patient_name,
            patient_email=patient_email,
            amount=fee,
            payment_method=payment_method,
            transaction_id=transaction_id,
            status='Completed'
        )

        request.session['last_payment_id'] = payment.id

        messages.success(
            request,
            "Consultation booking fee paid successfully!"
        )

        return redirect('payment_success')

    return render(
        request,
        'payment.html',
        {
            'doctor': doctor,
            'fee': fee
        }
    )


@login_required(login_url='login')
def payment_success(request):
    payment_id = request.session.get('last_payment_id')

    if not payment_id:
        return redirect('home')

    payment = Payment.objects.get(id=payment_id)

    return render(request,'payment_success.html',{'payment': payment})


@login_required(login_url='login')
def payment_history(request):
    payments = Payment.objects.all().order_by('-created_at')

    total_collected = Payment.objects.filter(
        status='Completed').aggregate(Sum('amount'))['amount__sum'] or 0

    total_count = Payment.objects.count()

    context = {
        'payments': payments,
        'total_collected': total_collected,
        'total_count': total_count
    }

    return render( request,'payment.html',context)

