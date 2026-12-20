from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from .models import Product

# Create your views here.
def product_details(request,slug):
     product = get_object_or_404(Product, slug=slug)
     return render(request,'shop/product_detail.html',{'product':product})

def product_list(request):

    products = Product.objects.filter(availability=True)
    
    query=request.GET.get('q')
    if query: products= products.filter(name__icontains=query)
    return render(request,'shop/product_list.html',{'products':products,'query':query})