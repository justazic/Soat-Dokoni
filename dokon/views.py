from django.shortcuts import render
from django.http import HttpResponse
from .models import Soat, Kategoriya 

def bosh_sahifa(request):
    return render(request, 'bosh_sahifa.html')

def brendlar_royxati(request):
    kategoriyalar = Kategoriya.objects.all()
    context = {'kategoriyalar': kategoriyalar}
    return render(request, 'kategoriyalar_royxati.html', context)

def bren_soatlari(request, kategoriya_id):
    kategoriya = Kategoriya.objects.get(id=kategoriya_id)
    soatlar = Soat.objects.filter(kategoriya=kategoriya)
    context = {'kategoriya': kategoriya,'soatlar': soatlar}
    return render(request, 'kategoriya_soatlari.html', context)

def soat_batafsil(request, soat_id):
    soat = Soat.objects.get(id=soat_id)
    context = {'soat': soat}
    return render(request, 'soat_batafsil.html', context)

