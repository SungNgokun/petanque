from django.shortcuts import render

from apps.registrations.models import Registration
from apps.admin_panel.models import Announcement


# Create your views here.
def home(request):
    return render(request, 'home.html')



def bracket(request):
    teams = Registration.objects.all().order_by('created_at')
    announcement = Announcement.objects.filter(id=1, is_active=True).first()
    return render(request, 'bracket.html', {
        'teams': teams,
        'total_teams': teams.count(),
        'announcement': announcement,
    })