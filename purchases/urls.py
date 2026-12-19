from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PurchasedItemDetailView, PurchaseViewSet, PurchasedItemListView

router = DefaultRouter()
router.register(r'purchases', PurchaseViewSet, basename='purchase')

urlpatterns = [
    path('', include(router.urls)),
    path('purchased-items/', PurchasedItemListView.as_view(), name='purchased-item-list'),
    path('purchased-items/<int:pk>/', PurchasedItemDetailView.as_view(), name='purchased-item-detail'),

]
