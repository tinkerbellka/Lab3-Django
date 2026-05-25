from django.urls import path
from django.views.generic import RedirectView

from . import views

urlpatterns = [
    path('', RedirectView.as_view(url='carts/', permanent=False)),
    path('carts/', views.cart_list, name='cart_list'),
]
