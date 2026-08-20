from product import Product

products = []

def add_product(product_id, name, category, price, quantity):
    for product in products:
        if product.get_product_id() == product_id:
            return "Product ID Already Exists"
    if price <= 0:
        return "Invalid Price"
    if quantity < 0:
        return "Invalid Quantity"
    product = Product(product_id, name, category, price, quantity)
    products.append(product)
    return "Product Added Successfully"

def view_products():
    if len(products) == 0:
        return False
    for product in products:
        product.display()
    return True


def search_product(search_id):
    for product in products:
        if product.get_product_id() == search_id:
            return product
    return None


def update_product(update_id, choice, value):
    for product in products:
        if product.get_product_id() == update_id:
            if choice == 1:
                product.set_name(value)
            elif choice == 2:
                product.set_category(value)
            elif choice == 3:
                if not product.set_price(value):
                    return "Invalid Price"
            elif choice == 4:
                if not product.set_quantity(value):
                    return "Invalid Quantity"
            else:
                return False
            return True
    return None

def delete_product(delete_id):
    for product in products:
        if product.get_product_id() == delete_id:
            products.remove(product)
            return True
    return False

def purchase_product(product_id, purchase_qty):
    for product in products:
        if product.get_product_id() == product_id:
            if purchase_qty <= 0:
                return "Invalid Quantity"
            if purchase_qty > product.get_quantity():
                return "Insufficient Quantity"
            product.set_quantity(product.get_quantity() - purchase_qty)
            total = product.get_price() * purchase_qty
            return {
                "product": product,
                "quantity": purchase_qty,
                "total": total
            }
    return None