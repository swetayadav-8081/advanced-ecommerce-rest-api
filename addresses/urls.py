from django.urls import path

from .views import (
    AddAddressAPIView,
    AddressListAPIView,
    UpdateAddressAPIView,
    DeleteAddressAPIView
)

urlpatterns = [

    path(
        'address/add/',
        AddAddressAPIView.as_view(),
        name='add-address'
    ),

    path(
        'address/',
        AddressListAPIView.as_view(),
        name='address-list'
    ),

    path(
        'address/update/<int:address_id>/',
        UpdateAddressAPIView.as_view(),
        name='update-address'
    ),

    path(
        'address/delete/<int:address_id>/',
        DeleteAddressAPIView.as_view(),
        name='delete-address'
    ),
]