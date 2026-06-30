from django.urls import path

from .views import (
    CategoryListAPIView,
    ProductListAPIView,
    ProductSearchAPIView,
    AddToCartAPIView,
    CartListAPIView,
    UpdateCartAPIView,
    RemoveFromCartAPIView,
    AddReviewAPIView,
    ProductReviewAPIView,
    AddWishlistAPIView,
    WishlistListAPIView,
    RemoveWishlistAPIView,
    LowStockAPIView
)

urlpatterns = [

    path(
        'categories/',
        CategoryListAPIView.as_view(),
        name='categories'
    ),

    path(
        'products/',
        ProductListAPIView.as_view(),
        name='products'
    ),

    path(
        'products/search',
        ProductSearchAPIView.as_view(),
        name='product-search'
    ),

    path(
        'cart/add/',
        AddToCartAPIView.as_view(),
        name='add-to-cart'
    ),

    path(
        'cart/',
        CartListAPIView.as_view(),
        name='cart-list'
    ),

    path(
        'cart/update/<int:cart_id>/',
        UpdateCartAPIView.as_view(),
        name='update-cart'
    ),

    path(
        'cart/remove/<int:cart_id>/',
        RemoveFromCartAPIView.as_view(),
        name='remove-cart'
    ),
    path(
        'reviews/add/',
        AddReviewAPIView.as_view(),
        name='add-review'
    ),

    path(
        'reviews/<int:product_id>/',
        ProductReviewAPIView.as_view(),
        name='product-reviews'
    ),

    path(
        'wishlist/add/',
        AddWishlistAPIView.as_view(),
        name='add-wishlist'
    ),

    path(
        'wishlist/',
        WishlistListAPIView.as_view(),
        name='wishlist-list'
    ),

    path(
        'wishlist/remove/<int:wishlist_id>/',
        RemoveWishlistAPIView.as_view(),
        name='remove-wishlist'
    ),

    path(
        'low-stock/',
        LowStockAPIView.as_view(),
        name='low-stock'
    ),
]


