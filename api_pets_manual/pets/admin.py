from django.contrib import admin
from .models import modelos
for _ in modelos:
    admin.site.register(_)