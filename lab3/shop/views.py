from django.shortcuts import render

from .models import Cart


def cart_list(request):
    carts = (
        Cart.objects.select_related('buyer')
        .prefetch_related('items__product')
        .all()
    )
    return render(request, 'shop/carts.html', {'carts': carts})
