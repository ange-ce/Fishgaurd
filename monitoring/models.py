from django.db import models

class MonitoringSite(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Sensor(models.Model):
     SENSOR_TYPES = [
        ('ultrasonic', 'Ultrasonic Sensor'),
        ('temperature', 'Temperature Sensor'),
    ]

     name = models.CharField(max_length=100)
     sensor_type = models.CharField(max_length=20, choices=SENSOR_TYPES)
     site = models.ForeignKey(
        MonitoringSite,
        on_delete=models.CASCADE,
        related_name='sensors'
    )
     is_active = models.BooleanField(default=True)
     installed_at = models.DateTimeField(auto_now_add=True)

     def __str__(self):
        return self.name

class FishReading(models.Model):
     sensor = models.ForeignKey(
        Sensor,
        on_delete=models.CASCADE,
        related_name='fish_readings'
    )

     adult_count = models.PositiveIntegerField()
     juvenile_count = models.PositiveIntegerField()
     recorded_at = models.DateTimeField(auto_now_add=True)

     def __str__(self):
        return f"Fish reading from {self.sensor.name}"

class WaterReading(models.Model):
     sensor = models.ForeignKey(
        Sensor,
        on_delete=models.CASCADE,
        related_name='water_readings'
    )

     temperature = models.DecimalField(
        max_digits=5,
        decimal_places=2
    )

     recorded_at = models.DateTimeField(auto_now_add=True)

     def __str__(self):
        return f"Water temperature: {self.temperature}°C"

     
class Alert(models.Model):

    ALERT_LEVELS = [
        ('GREEN', 'Green'),
        ('YELLOW', 'Yellow'),
        ('RED', 'Red'),
    ]

    site = models.ForeignKey(
        MonitoringSite,
        on_delete=models.CASCADE,
        related_name='alerts'
    )

    status = models.CharField(
        max_length=10,
        choices=ALERT_LEVELS
    )

    message = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.status} alert - {self.site.name}"

# Create your models here.
