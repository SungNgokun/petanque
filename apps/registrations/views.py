from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .forms import RegistrationForm
from .models import Registration

def register_team(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save(commit=False)
            registration.status = 'PENDING'  # สมัครใหม่ = รอแอดมินยืนยันสิทธิ์
            registration.save()
            # จำ id ไว้เพื่อไปหน้าเช็คสถานะ
            request.session['last_registration_id'] = registration.id
            return redirect('register_success')
    else:
        form = RegistrationForm()
    return render(request, 'register.html', {'form': form})

def register_success(request):
    reg_id = request.session.get('last_registration_id')
    registration = None
    if reg_id:
        registration = get_object_or_404(Registration, id=reg_id)
    return render(request, 'register_success.html', {'registration': registration})