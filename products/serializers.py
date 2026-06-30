from rest_framework import serializers
from .models import Category, Product
from .models import Cart
from .models import Review
from .models import Wishlist
from django.db.models import Avg, Count

class CategorySerializer(serializers.ModelSerializer):

    class Meta:

        model = Category

        fields = '__all__'


class ProductSerializer(serializers.ModelSerializer):

    category = CategorySerializer(
        read_only=True
    )

    class Meta:

        model = Product

        fields = '__all__'

class CartSerializer(serializers.ModelSerializer):

    product_name = serializers.CharField(
        source='product.name',
        read_only=True
    )

    class Meta:
        model = Cart

        fields = [
            'id',
            'product',
            'product_name',
            'quantity'
        ]

class ReviewSerializer(serializers.ModelSerializer):

    user_name = serializers.CharField(
        source='user.username',
        read_only=True
    )

    class Meta:
        model = Review
        fields = [
            'id',
            'user',
            'user_name',
            'product',
            'rating',
            'comment',
            'created_at'
        ]
        read_only_fields = ['user']

class WishlistSerializer(serializers.ModelSerializer):

    class Meta:
        model = Wishlist
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):

    average_rating = serializers.SerializerMethodField()

    total_reviews = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields = '__all__'

    def get_average_rating(self, obj):

        avg = obj.reviews.aggregate(
            Avg('rating')
        )['rating__avg']

        return round(avg, 1) if avg else 0

    def get_total_reviews(self, obj):

        return obj.reviews.count()