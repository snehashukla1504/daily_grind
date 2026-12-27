from django.shortcuts import render

def home(request):
    return render(request, "cafe/index.html")


def menu(request):
    return render(request, "cafe/menu.html")


def about(request):
    return render(request, "cafe/about.html")


def reservations(request):
    return render(request, "cafe/reservations.html")


def contact(request):
    return render(request, "cafe/contact.html")