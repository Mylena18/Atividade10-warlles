from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse("Bem-vindo ao blog!")   

def post(request, ano, slug):
    return HttpResponse(f"Exibindo o post do ano {ano} com o slug '{slug}'.")

def autor(request, nome):
    return HttpResponse(f"Exibindo posts do autor: {nome}.")    
# Create your views here.
