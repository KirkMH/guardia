from django.shortcuts import render
from .models import Patient


def page(request):
    return render(request, 'guardia.html')

def patient_info(request, patient_id):
    patient = Patient.objects.get(id=patient_id)
    return render(request, 'patient-info.html', {'patient': patient})
