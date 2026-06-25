from django.shortcuts import render

def index(request):
    context = {
        'curso': 'Engenheiro de Qualidade de Software'
    }
    return render(request, 'core/index.html', context)

def contact(request):
    return render(request, 'core/contact.html')