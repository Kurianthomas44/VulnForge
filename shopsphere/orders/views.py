from django.shortcuts import render,redirect,get_object_or_404
from django.views.decorators.http import require_POST
from shop.models import Product
from .cart import  Cart
from .models import OrderItem
from .forms import OrderCreateForm
from django.contrib.auth.decorators import login_required


# Create your views here.



@require_POST
def cart_add(request,product_id):
    cart=Cart(request)
    product=get_object_or_404(Product,id=product_id)
    quantity= int(request.POST.get('quantity',1))
    cart.add(product,quantity)
    return redirect('cart_detail')


@require_POST
def cart_remove(request,product_id):
    cart= Cart(request)
    product=get_object_or_404(Product,id=product_id)
    cart.remove(product)
    return redirect('cart_direct')

def cart_detail(request):
    cart=Cart(request)
    return render(request, 'orders/cart_detail.html',{'cart':cart})


def order_create(request):
    cart=Cart(request)
    if len(cart)==0:
        return redirect('cart_detail')
    if request.method== 'POST':
        form= OrderCreateForm(request.POST)
        if form.is_valid():
            order=form.save(commit=False)
            if request.user.is_authenticated:
                order.user=request.user
            order.save()
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    price=item['price'],
                    quantity=item['quantity']
                )
                cart.clear()
                return render(request,'orders/order_created.html',{'order':order})
    else:
        form= OrderCreateForm()

    return render(request,'orders/order_create.html',{'cart':cart,'form':form})



@login_required
def my_orders(request):
    orders=request.user.orders.all()
    return render(request,'orders/my_orders.html',{'orders':orders})

