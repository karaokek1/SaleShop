from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Sum
from .models import *
from .forms import *


# =========================
# CUSTOMER
# =========================

def customers(request):
    data = Customer.objects.all()

    return render(request, 'customers.html', {
        'data': data
    })


def add_customer(request):
    form = CustomerForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('customers')

    return render(request, 'form.html', {
        'form': form
    })


def edit_customer(request, id):
    item = get_object_or_404(Customer, id=id)

    form = CustomerForm(request.POST or None, instance=item)

    if form.is_valid():
        form.save()
        return redirect('customers')

    return render(request, 'form.html', {
        'form': form
    })


def delete_customer(request, id):
    item = get_object_or_404(Customer, id=id)

    item.delete()

    return redirect('customers')


# =========================
# SELLER
# =========================

def sellers(request):
    data = Seller.objects.all()

    return render(request, 'sellers.html', {
        'data': data
    })


def add_seller(request):
    form = SellerForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('sellers')

    return render(request, 'form.html', {
        'form': form
    })


def edit_seller(request, id):
    item = get_object_or_404(Seller, id=id)

    form = SellerForm(request.POST or None, instance=item)

    if form.is_valid():
        form.save()
        return redirect('sellers')

    return render(request, 'form.html', {
        'form': form
    })


def delete_seller(request, id):
    item = get_object_or_404(Seller, id=id)

    item.delete()

    return redirect('sellers')


# =========================
# PRODUCT
# =========================

def products(request):
    data = Product.objects.all()

    return render(request, 'products.html', {
        'data': data
    })


def add_product(request):
    form = ProductForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('products')

    return render(request, 'form.html', {
        'form': form
    })


def edit_product(request, id):
    item = get_object_or_404(Product, id=id)

    form = ProductForm(request.POST or None, instance=item)

    if form.is_valid():
        form.save()
        return redirect('products')

    return render(request, 'form.html', {
        'form': form
    })


def delete_product(request, id):
    item = get_object_or_404(Product, id=id)

    item.delete()

    return redirect('products')


# =========================
# SALES
# =========================

def sales(request):
    data = Sale.objects.all()

    return render(request, 'sales.html', {
        'data': data
    })


def add_sale(request):
    form = SaleForm(request.POST or None)

    if form.is_valid():
        form.save()
        return redirect('sales')

    return render(request, 'form.html', {
        'form': form
    })


def edit_sale(request, id):
    item = get_object_or_404(Sale, id=id)

    form = SaleForm(request.POST or None, instance=item)

    if form.is_valid():
        form.save()
        return redirect('sales')

    return render(request, 'form.html', {
        'form': form
    })


def delete_sale(request, id):
    item = get_object_or_404(Sale, id=id)

    item.delete()

    return redirect('sales')

# Усі покупці заданого продавця

def customers_by_seller(request, seller_id):
    seller = Seller.objects.get(id=seller_id)

    sales = Sale.objects.filter(seller=seller)

    return render(request, 'report.html', {
        'title': 'Покупці продавця',
        'sales': sales
    })


# Продажі за датою

def sales_by_date(request):
    date = request.GET.get('date')

    sales = Sale.objects.filter(sale_date=date)

    return render(request, 'report.html', {
        'title': 'Продажі за датою',
        'sales': sales
    })


# Продавці які продали товар

def sellers_by_product(request, product_id):
    product = Product.objects.get(id=product_id)

    sales = Sale.objects.filter(product=product)

    return render(request, 'report.html', {
        'title': 'Продавці товару',
        'sales': sales
    })


# Покупці які купили товар

def customers_by_product(request, product_id):
    product = Product.objects.get(id=product_id)

    sales = Sale.objects.filter(product=product)

    return render(request, 'report.html', {
        'title': 'Покупці товару',
        'sales': sales
    })


# Загальна сума продажів за день

def total_sales_by_date(request):
    date = request.GET.get('date')

    total = Sale.objects.filter(
        sale_date=date
    ).aggregate(Sum('total_price'))

    return render(request, 'total.html', {
        'total': total
    })

# Найпопулярніший товар

def best_product(request):
    data = Sale.objects.values(
        'product__name'
    ).annotate(
        total=Sum('quantity')
    ).order_by('-total').first()

    return render(request, 'best.html', {
        'data': data
    })


# Найкращий продавець

def best_seller(request):
    data = Sale.objects.values(
        'seller__name'
    ).annotate(
        total=Sum('total_price')
    ).order_by('-total').first()

    return render(request, 'best.html', {
        'data': data
    })


# Найкращий покупець

def best_customer(request):
    data = Sale.objects.values(
        'customer__name'
    ).annotate(
        total=Sum('total_price')
    ).order_by('-total').first()

    return render(request, 'best.html', {
        'data': data
    })