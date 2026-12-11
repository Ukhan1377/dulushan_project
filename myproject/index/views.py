from django.shortcuts import render
from .models import Worker, Client

def index_page(request):
    all_workers = Worker.objects.all()
    all_clients = Client.objects.all()
    
    context = {
        'workers': all_workers,
        'clients': all_clients,
    }
    return render(request, 'index.html', context)
