from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Product, Article, CompanyInfo

def home(request):
    """Главная страница"""
    recent_products = Product.objects.all().order_by('-created_at')[:4]
    recent_news = Article.objects.filter(content_type='news', is_published=True)[:3]
    
    return render(request, 'store/home.html', {
        'recent_products': recent_products,
        'recent_news': recent_news,
    })

def about(request):
    """Страница 'О компании'"""
    company_info = CompanyInfo.objects.first()
    return render(request, 'store/about.html', {
        'company_info': company_info
    })

def news(request):
    """Страница с новостями"""
    news_list = Article.objects.filter(content_type='news', is_published=True)
    return render(request, 'store/news.html', {
        'news_list': news_list,
    })

def article_detail(request, article_id):
    """Детальная страница новости"""
    article = get_object_or_404(Article, id=article_id, is_published=True)
    return render(request, 'store/article_detail.html', {
        'article': article
    })

def catalog(request):
    """Каталог товаров"""
    products = Product.objects.all()
    
    category = request.GET.get('category')
    if category and category != 'Все':
        products = products.filter(category=category)
    
    min_price = request.GET.get('min_price')
    if min_price:
        products = products.filter(price__gte=min_price)
    
    max_price = request.GET.get('max_price')
    if max_price:
        products = products.filter(price__lte=max_price)
    
    in_stock = request.GET.get('in_stock')
    if in_stock:
        products = products.filter(stock__gt=0)
    
    sort_by = request.GET.get('sort_by', '-created_at')
    products = products.order_by(sort_by)
    
    paginator = Paginator(products, 9)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = Product.CATEGORY_CHOICES
    
    filters = {
        'category': category,
        'min_price': min_price,
        'max_price': max_price,
        'in_stock': in_stock,
        'sort_by': sort_by,
    }
    
    return render(request, 'store/catalog.html', {
        'page_obj': page_obj,
        'categories': categories,
        'filters': filters,
    })

def product_detail(request, product_id):
    """Детальная страница товара"""
    product = get_object_or_404(Product, id=product_id)
    related_products = Product.objects.filter(category=product.category).exclude(id=product_id)[:4]
    return render(request, 'store/product_detail.html', {
        'product': product,
        'related_products': related_products
    })

def search(request):
    """Поиск товаров"""
    query = request.GET.get('q', '')
    products = Product.objects.filter(
        Q(title__icontains=query) | 
        Q(description__icontains=query)
    )
    
    return render(request, 'store/search.html', {
        'products': products,
        'query': query
    })

# АДМИНКА ДЛЯ ТОВАРОВ
def myadmin(request):
    """Страница админки со всеми товарами"""
    products = Product.objects.all().order_by('-created_at')
    return render(request, 'store/myadmin.html', {
        'products': products
    })

def product_add(request):
    """Добавление товара"""
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')
        price = request.POST.get('price')
        category = request.POST.get('category')
        stock = request.POST.get('stock')
        
        Product.objects.create(
            title=title,
            description=description,
            price=price,
            category=category,
            stock=stock
        )
        return redirect('myadmin')
    
    categories = Product.CATEGORY_CHOICES
    return render(request, 'store/product_form.html', {
        'categories': categories,
        'action': 'Добавить'
    })

def product_edit(request, product_id):
    """Редактирование товара"""
    product = get_object_or_404(Product, id=product_id)
    
    if request.method == 'POST':
        product.title = request.POST.get('title')
        product.description = request.POST.get('description')
        product.price = request.POST.get('price')
        product.category = request.POST.get('category')
        product.stock = request.POST.get('stock')
        product.save()
        return redirect('myadmin')
    
    categories = Product.CATEGORY_CHOICES
    return render(request, 'store/product_form.html', {
        'product': product,
        'categories': categories,
        'action': 'Редактировать'
    })

def product_delete(request, product_id):
    """Удаление товара"""
    product = get_object_or_404(Product, id=product_id)
    product.delete()
    return redirect('myadmin')