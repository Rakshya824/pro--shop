from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.contrib.auth.decorators import login_required, user_passes_test
from base.models import Product, Review

def getProducts(request):
    query = request.GET.get('keyword', '')
    category = request.GET.get('category', '')
    sort = request.GET.get('sort', '')

    products = Product.objects.filter(name__icontains=query)

    if category:
        products = products.filter(category=category)

    if sort == 'price_asc':
        products = products.order_by('price')
    elif sort == 'price_desc':
        products = products.order_by('-price')
    elif sort == 'rating':
        products = products.order_by('-rating')
    elif sort == 'newest':
        products = products.order_by('-createdAt')
    else:
        products = products.order_by('-createdAt')

    # Get distinct categories for sidebar
    categories = Product.objects.values_list('category', flat=True).distinct()
    
    # Get featured products
    featured_products = Product.objects.filter(isFeatured=True).order_by('-rating')[:5]
    # If no featured products, fallback to top rated
    if not featured_products:
        featured_products = Product.objects.filter(rating__gte=4).order_by('-rating')[:5]

    page = request.GET.get('page')
    paginator = Paginator(products, 8)

    try:
        products = paginator.page(page)
    except PageNotAnInteger:
        products = paginator.page(1)
    except EmptyPage:
        products = paginator.page(paginator.num_pages)

    context = {
        'products': products, 
        'categories': categories, 
        'featured_products': featured_products,
        'current_category': category,
        'current_sort': sort,
        'keyword': query
    }
    return render(request, 'home.html', context)

def getProduct(request, pk):
    product = get_object_or_404(Product, _id=pk)
    context = {
        'product': product,
        'range': range(1, product.countInStock + 1)
    }
    return render(request, 'product.html', context)

# Placeholder for other views to be converted
def createProduct(request):
    pass

def updateProduct(request, pk):
    pass

def deleteProduct(request, pk):
    pass

def uploadImage(request):
    pass

def createProductReview(request, pk):
    pass

def getTopProducts(request):
    pass

