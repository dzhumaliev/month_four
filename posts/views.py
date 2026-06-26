from django.shortcuts import render
from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import render

# Create your views here.
def home(request):
    return HttpResponse("<h1>Hello World!</h1>")

def about(request):
    name = "Isak"
    age = 28
    nickname = "isdzh"

    response = f"<h1>{name}</h1><h2>{age}</h2><p>{nickname}</p>"

    return HttpResponseBadRequest(response)

def test(request):
    name = "Isak"
    return render(request, "index.html", context={"name": name})


def images(request):
    return render(request, "images.html")


def geeks_info(request):
    url = "https://online.geeks.kg"
    return HttpResponse(f"<h1>Geeks</h1><p>{url}</p>")