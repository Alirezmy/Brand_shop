from products.models import Product, Category

def lst_category(request):
    categories = list(Category.objects.all())
    return categories

def lst_category_product(category_id):
    products = category_id.products.all()
    return products

def search_item(request):
    search = request.GET.get('search')
    if search:
        products = Product.objects.filter(title__icontains=search)
        return products
    else:
        products = Product.objects.all()
        return products

