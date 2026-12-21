from django.shortcuts import render, get_object_or_404, redirect
from .models import Product
from .forms import ReviewForm
from django.db.models import Avg,Count


def product_list(request):
    products = Product.objects.filter(availability=True).annotate(
        avg_rating=Avg('reviews__rating'),
        review_count=Count('reviews'),
    )
    query = request.GET.get('q')
    if query:
        products = products.filter(name__icontains=query)
    return render(request, 'shop/product_list.html', {'products': products, 'query': query})


def product_details(request, slug):
    product = get_object_or_404(Product, slug=slug)
    reviews = product.reviews.all()

    if request.method == 'POST' and request.user.is_authenticated:
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.product = product
            review.user = request.user
            review.save()
            return redirect('product_details', slug=product.slug)
    else:
        form = ReviewForm()

    return render(request, 'shop/product_detail.html', {
        'product': product,
        'reviews': reviews,
        'form': form,
    })
