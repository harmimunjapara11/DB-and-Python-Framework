from django.db import models

class Doctor(models.Model):
    dname = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)
    hospital = models.CharField(max_length=100)
    mobile = models.CharField(max_length=15)   
    email = models.EmailField()

    def __str__(self):
        return self.dname

class Payment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='payments')
    patient_name = models.CharField(max_length=100)
    patient_email = models.EmailField()
    amount = models.DecimalField(max_digits=10, decimal_places=2, default=500.00)
    payment_method = models.CharField(max_length=50)
    transaction_id = models.CharField(max_length=100, unique=True)
    status = models.CharField(max_length=20, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_name} - {self.doctor.dname} - {self.amount} ({self.status})"