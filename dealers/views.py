from django.http import HttpResponse

def home(request):
    return HttpResponse('<h1>Cars Dealership</h1><p>Django application is running.</p>')
