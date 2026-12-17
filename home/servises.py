from products.models import Product, Category

def get_category():
    category_items = []
    categorys = Category.objects.all()
    for category in categorys:
        category_items.append({"id": category.id, "name": category.name})
    return category_items

def get_products_by_category(category_id):
    category = Product.objects.filter(category_id=category_id)
    return category

def search_products(product_name):
    products = Product.objects.filter(name__icontains=product_name)
    return products