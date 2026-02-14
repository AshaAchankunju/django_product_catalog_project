from django.shortcuts import render
from .models import Product,Category,Tag
# Create your views here.

def product_list(request):
    products=Product.objects.all()
    search_query = request.GET.get('search', '').strip()
    category_id=request.GET.get('category')
    tag_ids=request.GET.getlist('tags')

    #search by description
    if search_query:
        products = products.filter(description__icontains=search_query)
    
    #filter by category
    if category_id and category_id.isdigit():
        products = products.filter(category_id=int(category_id))

    #filter by tag
    if tag_ids:
        for tag_id in tag_ids:
            products = products.filter(tags__id=tag_id)
        products = products.distinct()
    
    context = {
        'products' : products,
        'categories' : Category.objects.all(),
        'tags' : Tag.objects.all(),
        'search_query' : search_query,
        'selected_category' : category_id,
        'selected_tags' : tag_ids,

    }
    return render(request, 'product_list.html', context)