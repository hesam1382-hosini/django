from django.shortcuts import render


def cat(request):
    return render(request, 'cat.html')


def dog(request):
    return render(request, 'dog.html')


def eagle(request):
    return render(request, 'eagle.html')
