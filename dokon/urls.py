from django.urls import path
from .views import bosh_sahifa, brendlar_royxati, bren_soatlari, soat_batafsil 

urlpatterns = [
    path('', bosh_sahifa, name='bosh_sahifa' ),
    path('kategoriya/', brendlar_royxati, name='kategoriyalar_royxati'),
    path('kategoriya/<int:kategoriya_id>/', bren_soatlari, name='kategoriya_soatlari'),
    path('soat/<int:soat_id>/', soat_batafsil, name='soat_batafsil'),
]
