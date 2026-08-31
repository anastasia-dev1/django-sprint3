from django.shortcuts import render


def about(request):
    """Отобразить страницу «О проекте»."""
    return render(request, 'pages/about.html')


def rules(request):
    """Отобразить страницу с правилами проекта."""
    return render(request, 'pages/rules.html')
