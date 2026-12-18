from django.shortcuts import render
from rest_framework import generics
from .models import Country
from .serializers import CountrySerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework import filters

# Create your views here.

class CountryListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter]
    search_fields = ['name', 'continent', 'country_code']
    queryset = Country.objects.all()
    serializer_class = CountrySerializer


class CountryAllListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    queryset = Country.objects.all()
    serializer_class = CountrySerializer
    pagination_class = None


