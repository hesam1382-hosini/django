from django.shortcuts import render


def sayhello(request):
    return render(request, 'index.html')
