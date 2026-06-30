from django.shortcuts import render
from products.models import Cart
from django.db.models import Sum

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .models import Order, OrderItem, Coupon
from .serializers import OrderSerializer
from django.shortcuts import get_object_or_404
from addresses.models import Address



class OrderListAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        orders = Order.objects.filter(
            user=request.user
        )

        serializer = OrderSerializer(
            orders,
            many=True
        )

        return Response(serializer.data)

class PlaceOrderAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):
        
        address_id = request.data.get('address_id')
        try:
            address = Address.objects.get(
                id=address_id,
                user=request.user
            )

        except Address.DoesNotExist:

            return Response(
                {
                    "error": "Address not found"
                },
                status=404
            )
        cart_items = Cart.objects.filter(
            user=request.user
        )

        if not cart_items.exists():

            return Response(
                {
                    'error': 'Cart is empty'
                },
                status=400
            )
        
        coupon_code = request.data.get('coupon_code')
        total_amount = 0

        for item in cart_items:

            total_amount += (
                item.product.price * item.quantity
            )

            discount_amount = 0

            if coupon_code:

                try:

                    coupon = Coupon.objects.get(
                        code=coupon_code,
                        active=True
                    )

                    discount_amount = (
                    total_amount *
                    coupon.discount_percentage
                    ) / 100

                except Coupon.DoesNotExist:

                    return Response(
                        {
                            "error": "Invalid Coupon"
                        },
                        status=400
                    )

            final_amount = total_amount - discount_amount
        for item in cart_items:

            if item.product.stock < item.quantity:

                return Response(
                    {
                        'error': f'{item.product.name} is out of stock'
                    },
                    status=400
                )

        order = Order.objects.create(
            user=request.user,
            address=address,
            total_amount=total_amount,
            discount_amount=discount_amount,
            final_amount=final_amount

        )

        for item in cart_items:

            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )

            item.product.stock -= item.quantity
            item.product.save()

        cart_items.delete()

        return Response(
            {
                'message': 'Order placed successfully',
                'order_id': order.id,
                "total_amount": total_amount,
                "discount_amount": discount_amount,
                "final_amount": final_amount
            }
        )

class OrderDetailAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request, order_id):

        order = get_object_or_404(
            Order,
            id=order_id,
            user=request.user
        )

        serializer = OrderSerializer(order)

        return Response(serializer.data)

class PaymentAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, order_id):

        order = get_object_or_404(
            Order,
            id=order_id,
            user=request.user
        )

        order.payment_status = "Paid"
        order.save()

        return Response(
            {
                "message": "Payment Successful",
                "order_id": order.id,
                "payment_status": order.payment_status
            }
        )

class SalesAnalyticsAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        total_orders = Order.objects.count()

        total_revenue = (
            Order.objects.aggregate(
                total=Sum('final_amount')
            )['total']
            or 0
        )

        total_products_sold = (
            OrderItem.objects.aggregate(
                total=Sum('quantity')
            )['total']
            or 0
        )

        return Response({
            "total_orders": total_orders,
            "total_revenue": total_revenue,
            "total_products_sold": total_products_sold
        })

class TopSellingProductsAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        top_products = (
            OrderItem.objects
            .values('product__name')
            .annotate(
                total_sold=Sum('quantity')
            )
            .order_by('-total_sold')
        )

        return Response(top_products)