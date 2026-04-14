from django.shortcuts import render, redirect
from .models import Product, Customer, Transaction, TransactionItem
from .utils import calculate_price


def create_transaction(request):
    if request.method == 'POST':
        customer_name = request.POST.get('customer')
        payment_method = request.POST.get('payment')

        customer, _ = Customer.objects.get_or_create(name=customer_name)

        transaction = Transaction.objects.create(
            customer=customer,
            payment_method=payment_method
        )

        total = 0

        for product in Product.objects.all():
            qty = int(request.POST.get(f'qty_{product.id}', 0))

            if qty > 0:
                subtotal = calculate_price(product, qty)

                TransactionItem.objects.create(
                    transaction=transaction,
                    product=product,
                    quantity=qty,
                    subtotal=subtotal
                )

                product.stock -= qty
                product.save()

                total += subtotal

        transaction.total_amount = total
        transaction.save()

        return redirect('analytics')

    products = Product.objects.all()
    return render(request, 'pos/create_transaction.html', {'products': products})


def analytics(request):
    transactions = Transaction.objects.all()

    daily = {}
    for t in transactions:
        date = t.date.date()
        daily[date] = daily.get(date, 0) + t.total_amount

    items = TransactionItem.objects.all()
    total_items = sum(item.quantity for item in items)

    most_sold = {}
    for item in items:
        name = item.product.name
        most_sold[name] = most_sold.get(name, 0) + item.quantity

    most_sold_item = max(most_sold, key=most_sold.get) if most_sold else None

    return render(request, 'pos/analytics.html', {
        'daily': daily,
        'total_items': total_items,
        'most_sold_item': most_sold_item
    })

def product_list(request):
    products = Product.objects.all()
    return render(request, 'pos/product_list.html', {'products': products})


def add_product(request):
    if request.method == 'POST':
        Product.objects.create(
            name=request.POST['name'],
            product_type=request.POST['type'],
            price=request.POST['price'],
            stock=request.POST['stock']
        )
        return redirect('product_list')

    return render(request, 'pos/add_product.html')


def delete_product(request, id):
    Product.objects.get(id=id).delete()
    return redirect('product_list')