from django.urls import path
from .views import OrderListAPIView, PlaceOrderAPIView , OrderDetailAPIView,PaymentAPIView, SalesAnalyticsAPIView, TopSellingProductsAPIView

urlpatterns = [

    path(
        '',
        OrderListAPIView.as_view(),
        name='orders'
    ),

    path(
        'place/',
        PlaceOrderAPIView.as_view(),
        name='place-order'
    ),

    path(
        '<int:order_id>/',
        OrderDetailAPIView.as_view(),
        name='order-detail'
    ),

    path(
        'payment/<int:order_id>/',
        PaymentAPIView.as_view(),
        name='payment'
    ),

    path(
        'analytics/',
        SalesAnalyticsAPIView.as_view(),
        name='analytics'
    ),

    path(
        'top-products/',
        TopSellingProductsAPIView.as_view(),
        name='top-products'
    ),

]