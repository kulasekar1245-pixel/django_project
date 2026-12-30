from django.shortcuts import render

def home(request):
    data = {
        'name': 'kulasekaran',
        'course': 'django'
    }

    s = ['ram', 'sita', 'arjun']

    return render(request, "home.html", {
        'name': data['name'],
        'course': data['course'],
        's': s
    })


def about(request):
    return render(request, "about.html")


def contact(request):
    return render(request, "contact.html")