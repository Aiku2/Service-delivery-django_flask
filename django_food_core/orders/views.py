from django.shortcuts import render
from .models import CourierType, Order

def index(request):
    created_order = None
    if request.method == 'POST':
        address = request.POST.get('address')
        distance = float(request.POST.get('distance'))
        courier_type_id = request.POST.get('courier_type')
        courier_type = CourierType.objects.get(id=courier_type_id)

        created_order = Order.objects.create(
            address=address,
            distance=distance,
            courier_type=courier_type
        )

    courier_types = CourierType.objects.all()
    orders = Order.objects.order_by('-id')[:10]
    return render(request, 'orders/index.html', {
        'courier_types': courier_types,
        'orders': orders,
        'created_order': created_order
    })
