from django.contrib import admin
from index.models import Client, Worker

admin.site.register(Worker)
admin.site.register(Client)
