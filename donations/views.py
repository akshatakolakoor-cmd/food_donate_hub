from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from .models import Donation

@require_http_methods(["GET", "POST"])
def donate(request):
    if request.method == 'POST':
        food = request.POST.get('food')
        qty = request.POST.get('qty')
        time = request.POST.get('time')
        location = request.POST.get('location')
        image = request.FILES.get('image')
        
        Donation.objects.create(
            food=food,
            qty=qty,
            time=time,
            location=location,
            image=image,
            status='Pending'
        )
        
        return redirect('success')
    
    return render(request, 'donations/donate.html')

def success(request):
    return render(request, 'donations/success.html')

def donations_list(request):
    donations = Donation.objects.all()
    return render(request, 'donations/list.html', {'donations': donations})
