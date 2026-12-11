from django.shortcuts import render,get_object_or_404
from django.http import HttpResponse
from .models import Product

# Create your views here.
def product_details(request,slug):
    return
def product_list(request):
    return render(request,'shop/product_list.html',{'products':Product.objects.filter(availability=True)})