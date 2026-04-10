from django.urls import path
from .views import products, stripe_webhook, subscriptions, stripe_webhook_subscription

urlpatterns = [
    #path('', products, name='products'),
    #path('stripe/webhook', stripe_webhook, name='stripe-webhook')
    path('', subscriptions, name='products'),
    path('stripe/webhook', stripe_webhook_subscription, name='stripe-webhook')
]
