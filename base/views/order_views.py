from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from base.models import Product, Order, OrderItem, ShippingAddress
from django.contrib import messages

def addToCart(request, pk):
    if request.method == 'POST':
        product = get_object_or_404(Product, _id=pk)
        qty = int(request.POST.get('qty'))
        
        cart = request.session.get('cart', {})
        
        cart[str(pk)] = {
            'product_id': pk,
            'name': product.name,
            'price': float(product.price),
            'image': product.image.url if product.image else '',
            'qty': qty
        }
        
        request.session['cart'] = cart
        return redirect('cart')

def removeFromCart(request, pk):
    cart = request.session.get('cart', {})
    if str(pk) in cart:
        del cart[str(pk)]
        request.session['cart'] = cart
    return redirect('cart')

def cart(request):
    cart = request.session.get('cart', {})
    cart_items = list(cart.values())
    total_items = sum(item['qty'] for item in cart_items)
    total_price = sum(item['price'] * item['qty'] for item in cart_items)
    
    context = {
        'cart_items': cart_items,
        'total_items': total_items,
        'total_price': total_price
    }
    return render(request, 'cart.html', context)

@login_required
def checkout(request):
    if request.method == 'POST':
        # Process order
        user = request.user
        cart = request.session.get('cart', {})
        
        if not cart:
            messages.error(request, "Your cart is empty")
            return redirect('cart')
            
        total_price = sum(item['price'] * item['qty'] for item in cart.values())
        
        order = Order.objects.create(
            user=user,
            paymentMethod='PayPal', # Default for now
            taxPrice=0,
            shippingPrice=0,
            totalPrice=total_price
        )
        
        ShippingAddress.objects.create(
            order=order,
            address=request.POST.get('address'),
            city=request.POST.get('city'),
            postalCode=request.POST.get('postalCode'),
            country=request.POST.get('country'),
            shippingPrice=0
        )
        
        for item_data in cart.values():
            product = Product.objects.get(_id=item_data['product_id'])
            OrderItem.objects.create(
                product=product,
                order=order,
                name=product.name,
                qty=item_data['qty'],
                price=item_data['price'],
                image=item_data['image']
            )
            product.countInStock -= item_data['qty']
            product.save()
            
        # Clear cart
        request.session['cart'] = {}
        
        return redirect('home') # Or order success page

    return render(request, 'checkout.html')

def getOrders(request):
    pass

def addOrderItems(request):
    pass

def getMyOrders(request):
    pass

def updateOrderToDelivered(request, pk):
    pass

def getOrderById(request, pk):
    pass

def updateOrderToPaid(request, pk):
    pass
