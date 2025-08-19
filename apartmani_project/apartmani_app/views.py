from django.shortcuts import render, redirect
from django.http import JsonResponse
from .forms import UpdateApartmanForm, DeleteApartmanForm, CreateApartmanForm
from pymongo import MongoClient
from bson import ObjectId
from decimal import Decimal
from django import template
from django.views.decorators.csrf import csrf_exempt
import json
import re

register = template.Library()

@register.filter
def get_object_id(value):
    return value.get('_id')

# Initialize MongoDB client
client = MongoClient('mongodb://localhost:27017/')
db = client['apartmani']
apartman_collection = db['apartman']

# Update Apartman View
def update_apartman(request, id):
    apartment = apartman_collection.find_one({"_id": ObjectId(id)})
    if not apartment:
        return JsonResponse({"error": "Apartman not found"}, status=404)
    
    if request.method == 'POST':
        form = UpdateApartmanForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            # Convert the Decimal object to float
            data['cijena'] = int(data['cijena'])
            apartman_collection.update_one(
                {"_id": ObjectId(id)},
                {"$set": {
                    "naziv": data['naziv'],
                    "adresa": data['adresa'],
                    "grad": data['grad'],
                    "broj_osoba": data['broj_osoba'],
                    "cijena": data['cijena'],
                    "status": data['status']
                }}
            )
            return redirect('lista_apartmana')
    else:
        form = UpdateApartmanForm(initial=apartment)  # Populate form with initial data
    return render(request, 'apartmani_app/update_apartman.html', {'form': form})
# Delete Apartman View
@csrf_exempt
def delete_apartman(request, id):
    apartman = apartman_collection.find_one({"_id": ObjectId(id)})
    if not apartman:
        return JsonResponse({"error": "Apartman not found"}, status=404)

    if request.method == 'POST':
        apartman_collection.delete_one({"_id": ObjectId(id)})
        return redirect('lista_apartmana')
    
    return render(request, 'apartmani_app/delete_apartman.html', {'apartman': apartman})

def lista_apartmana(request):
    apartmani = list(apartman_collection.find())
    for apartman in apartmani:
        apartman['_id'] = str(apartman['_id'])  # Convert ObjectId to string
    return render(request, 'apartmani_app/lista_apartmana.html', {'apartmani': apartmani})

# Create Apartman View
@csrf_exempt
def create_apartman(request):
    if request.method == 'POST':
        form = CreateApartmanForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            data['cijena'] = int(data['cijena'])  # Convert Decimal to float
            apartman_id = apartman_collection.insert_one(data).inserted_id
            return redirect('lista_apartmana')
    else:
        form = CreateApartmanForm()
    return render(request, 'apartmani_app/create_apartman.html', {'form': form})