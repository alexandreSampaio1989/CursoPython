from django.shortcuts import render
from django.shortcuts import get_object_or_404
from django.http import HttpResponse
from django.template import loader

from core.models import Product

def page_error_404(request, exception):
    template = loader.get_template('errors/404.html')
    return HttpResponse(content=template.render({'exception': exception}, request), content_type="text/html", charset="utf-8", status=404)
    #return render(request, 'errors/404.html', {'exception': exception}, status=404) -- Funcionamento Normal sem HttpResponse

def page_error_500(request, exception):
    template = loader.get_template('errors/500.html')
    return HttpResponse(content=template.render({'exception': exception}, request), content_type="text/html", charset="utf-8", status=500)

def index(request):
    products = Product.objects.all()
    context = {
        'products': products
    }
    return render(request, 'core/index.html', context)

def contact(request):
    return render(request, 'core/contact.html')

def products(request):
    products = Product.objects.all()
    context = {
        'products': products
    }
    return render(request, 'core/products.html', context)

def product(request, pk):
    #product = Product.objects.get(pk=pk)
    product = get_object_or_404(Product, pk=pk)
    context = {
        'product': product
    }
    return render(request, 'core/product.html', context)