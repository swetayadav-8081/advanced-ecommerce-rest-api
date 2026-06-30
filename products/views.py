from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Category, Product, Cart
from .serializers import CategorySerializer, ProductSerializer, CartSerializer
from django.core.paginator import Paginator
from .models import Review
from .serializers import ReviewSerializer
from .models import Wishlist
from .serializers import WishlistSerializer
 


class CategoryListAPIView(APIView):

    def get(self, request):

        categories = Category.objects.all()

        serializer = CategorySerializer(
            categories,
            many=True
        )

        return Response(serializer.data)

class ProductListAPIView(APIView):

    def get(self, request):

        products = Product.objects.all()

        # Category Filter
        category = request.GET.get('category')

        if category:
            products = products.filter(
                category__name__iexact=category
            )

        # Minimum Price Filter
        min_price = request.GET.get('min_price')

        if min_price:
            products = products.filter(
                price__gte=min_price
            )

        # Maximum Price Filter
        max_price = request.GET.get('max_price')

        if max_price:
            products = products.filter(
                price__lte=max_price
            )

        # Stock Filter
        in_stock = request.GET.get('in_stock')

        if in_stock == 'true':
            products = products.filter(
                stock__gt=0
            )

        # Pagination
        page_number = request.GET.get('page', 1)

        paginator = Paginator(products, 3)

        page_obj = paginator.get_page(page_number)

        serializer = ProductSerializer(
            page_obj,
            many=True
        )

        return Response({
            'total_pages': paginator.num_pages,
            'current_page': page_obj.number,
            'products': serializer.data
        })




class ProductSearchAPIView(APIView):

    def get(self, request):

        query = request.GET.get('q')

        products = Product.objects.filter(
            name__icontains=query
        )

        serializer = ProductSerializer(
            products,
            many=True
        )

        return Response(serializer.data)

class AddToCartAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        product_id = request.data.get('product_id')

        quantity = request.data.get('quantity', 1)

        try:

            product = Product.objects.get(
                id=product_id
            )

        except Product.DoesNotExist:

            return Response(
                {
                    'error': 'Product not found'
                },
                status=404
            )

        cart_item, created = Cart.objects.get_or_create(
            user=request.user,
            product=product
        )

        if not created:
            cart_item.quantity += int(quantity)

        else:
            cart_item.quantity = int(quantity)

        cart_item.save()

        return Response(
            {
                'message': 'Product added to cart'
            }
        )

class CartListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        cart_items = Cart.objects.filter(
            user=request.user
        )

        serializer = CartSerializer(
            cart_items,
            many=True
        )

        return Response(serializer.data)

class UpdateCartAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def patch(self, request, cart_id):

        try:

            cart_item = Cart.objects.get(
                id=cart_id,
                user=request.user
            )

        except Cart.DoesNotExist:

            return Response(
                {
                    'error': 'Cart item not found'
                },
                status=404
            )

        quantity = request.data.get('quantity')

        if not quantity:

            return Response(
                {
                    'error': 'Quantity is required'
                },
                status=400
            )

        cart_item.quantity = quantity
        cart_item.save()

        return Response(
            {
                'message': 'Cart updated successfully'
            }
        )

class RemoveFromCartAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, cart_id):

        try:

            cart_item = Cart.objects.get(
                id=cart_id,
                user=request.user
            )

        except Cart.DoesNotExist:

            return Response(
                {
                    'error': 'Cart item not found'
                },
                status=404
            )

        cart_item.delete()

        return Response(
            {
                'message': 'Item removed from cart'
            }
        )

class RemoveFromCartAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, cart_id):

        try:
            cart_item = Cart.objects.get(
                id=cart_id,
                user=request.user
            )

        except Cart.DoesNotExist:
            return Response(
                {'error': 'Cart item not found'},
                status=404
            )

        cart_item.delete()

        return Response(
            {'message': 'Item removed from cart'}
        )


class AddReviewAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = ReviewSerializer(
            data=request.data
        )

        if serializer.is_valid():

            serializer.save(
                user=request.user
            )

            return Response(
                serializer.data,
                status=201
            )

        return Response(
            serializer.errors,
            status=400
        )

class ProductReviewAPIView(APIView):

    def get(self, request, product_id):

        reviews = Review.objects.filter(
            product_id=product_id
        )

        serializer = ReviewSerializer(
            reviews,
            many=True
        )

        return Response(serializer.data)


class AddWishlistAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):

        product_id = request.data.get('product_id')

        try:
            product = Product.objects.get(
                id=product_id
            )

        except Product.DoesNotExist:

            return Response(
                {
                    'error': 'Product not found'
                },
                status=404
            )

        wishlist_item, created = Wishlist.objects.get_or_create(
            user=request.user,
            product=product
        )

        if not created:

            return Response(
                {
                    'message': 'Already in wishlist'
                }
            )

        return Response(
            {
                'message': 'Added to wishlist'
            }
        )

class WishlistListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        wishlist = Wishlist.objects.filter(
            user=request.user
        )

        serializer = WishlistSerializer(
            wishlist,
            many=True
        )

        return Response(serializer.data)

class RemoveWishlistAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def delete(self, request, wishlist_id):

        try:

            wishlist_item = Wishlist.objects.get(
                id=wishlist_id,
                user=request.user
            )

        except Wishlist.DoesNotExist:

            return Response(
                {
                    'error': 'Wishlist item not found'
                },
                status=404
            )

        wishlist_item.delete()

        return Response(
            {
                'message': 'Removed from wishlist'
            }
        )

class LowStockAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        low_stock_products = Product.objects.filter(
            stock__lt=10
        )

        serializer = ProductSerializer(
            low_stock_products,
            many=True
        )

        return Response(serializer.data)