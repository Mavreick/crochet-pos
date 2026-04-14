def calculate_price(product, quantity):
    base_price = product.price * quantity

    if product.product_type == 'plain' and quantity == 3:
        return 120
    elif product.product_type == 'two-tone' and quantity == 3:
        return 150

    return base_price