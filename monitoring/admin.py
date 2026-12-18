from django.contrib import admin
from .models import MonitoringSite, Sensor, FishReading, WaterReading, Alert

admin.site.register(MonitoringSite)
admin.site.register(Sensor)
admin.site.register(FishReading)
admin.site.register(WaterReading)
admin.site.register(Alert)
# Register your models here.
