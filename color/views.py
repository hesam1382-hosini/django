from django.shortcuts import render


def home(request):
    return render(request, 'index.html')


def red(request):
    return render(request, 'red.html')


def blue(request):
    return render(request, 'blue.html')


def green(request):
    return render(request, 'green.html')
