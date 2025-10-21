from django.urls import path, include
from rest_framework.routers import DefaultRouter
from flowers.views import FlowerViewSet,FlowerImageViewSet,CategoryViewSet,ReviewViewSet
from rest_framework_nested import routers
from orders.views import OrderViewSet, initiate_payment, payment_success,payment_fail,payment_cancel,CartViewSet,CartItemViewSet,HasOrderedFlower
from users.views import AddressViewSet, ContactFormView

router = routers.DefaultRouter()

router.register('flowers', FlowerViewSet, basename='flower')
router.register('categories', CategoryViewSet)
router.register('orders', OrderViewSet, basename='orders')
router.register('address', AddressViewSet, basename='address')
router.register('carts', CartViewSet, basename='carts')



flower_router = routers.NestedDefaultRouter(router, 'flowers', lookup='flower')
flower_router.register('images', FlowerImageViewSet, basename='flower-image')
flower_router.register('reviews', ReviewViewSet, basename='flower-review')
cart_router = routers.NestedDefaultRouter(router, 'carts', lookup='cart')
cart_router.register('items', CartItemViewSet, basename='cart-item')


urlpatterns = [
    path('', include(router.urls)),
    path('', include(flower_router.urls)),
    path('admin-dashboard/', include('admin_dashboard.urls')),
    path('api-auth/', include('rest_framework.urls')),
    path('auth/', include('djoser.urls')),
    path('auth/', include('djoser.urls.jwt')),
    path('payment/initiate', initiate_payment),
    path('payment/success/', payment_success),
    path('payment/fail/', payment_fail, name='payment-fail'),
    path('payment/cancel/', payment_cancel, name='payment-cancel'),
    path("contact/", ContactFormView.as_view(), name="contact"),
    path('orders/has-ordered/<int:flower_id>/', HasOrderedFlower.as_view())

]
