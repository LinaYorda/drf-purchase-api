from rest_framework.decorators import action
from django.shortcuts import render
from rest_framework import generics
from rest_framework import viewsets
from .models import Purchase, PurchasedItem
from .serializers import PurchaseSerializer, PurchasedItemSerializer
from rest_framework.response import Response
from .permissions import IsManager
from rest_framework.permissions import IsAuthenticated
from rest_framework import filters
import django_filters
from django_filters.rest_framework import DjangoFilterBackend


# Create your views here.

class PurchasedItemDetailView(generics.RetrieveUpdateAPIView):
    permission_classes = [IsAuthenticated]
    queryset = PurchasedItem.objects.all()
    serializer_class = PurchasedItemSerializer


class PurchasedItemListView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    queryset = PurchasedItem.objects.select_related('purchase').all()
    serializer_class= PurchasedItemSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['product_name']



class PurchaseFilter(django_filters.FilterSet):
    purchase_date_after = django_filters.DateFilter(field_name = 'purchase_date', lookup_expr='gte')
    purchase_date_before = django_filters.DateFilter(field_name = 'purchase_date', lookup_expr='lte')
    price_min = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    price_max = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    class Meta:
        model = Purchase
        fields = ['country', 'purchase_date_after', 'purchase_date_before', 'price_min', 'price_max']


class PurchaseViewSet(viewsets.ModelViewSet):

    def get_permissions(self):
        if self.action in ('list', 'retrieve'):
            return [IsAuthenticated()]
        return [IsAuthenticated(), IsManager()]


    filter_backends = [filters.SearchFilter, DjangoFilterBackend]
    search_fields = ['city', 'street_address', 'postal_code', 'country__name', 'items__product_name']
    filterset_class = PurchaseFilter
    #queryset = Purchase.objects.prefetch_related('items')
    queryset = Purchase.objects.select_related('country').prefetch_related('items')
    serializer_class = PurchaseSerializer

    @action(detail=True, methods=['post'])
    def refunds(self, request, pk=None):
        purchase = self.get_object()
        return Response({"status": "refunded", "purchase": purchase.id})



