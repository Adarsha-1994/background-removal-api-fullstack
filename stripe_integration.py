"""
Stripe Payment Integration for Background Removal API
Handles subscriptions, webhooks, and customer management
"""

from fastapi import APIRouter, HTTPException, Request, Header
from pydantic import BaseModel
import stripe
import os
from typing import Optional

# Initialize Stripe
stripe.api_key = os.getenv("STRIPE_SECRET_KEY", "sk_test_your_key_here")

router = APIRouter(prefix="/payments", tags=["payments"])

# Stripe Price IDs (create these in your Stripe Dashboard)
PRICE_IDS = {
    "starter": os.getenv("STRIPE_PRICE_STARTER", "price_starter_id"),
    "pro": os.getenv("STRIPE_PRICE_PRO", "price_pro_id"),
    "enterprise": os.getenv("STRIPE_PRICE_ENTERPRISE", "price_enterprise_id")
}

class CheckoutSession(BaseModel):
    priceId: str
    successUrl: Optional[str] = None
    cancelUrl: Optional[str] = None

class PortalSession(BaseModel):
    customerId: str

@router.post("/create-checkout-session")
async def create_checkout_session(session_data: CheckoutSession):
    """
    Create a Stripe Checkout session for subscription
    """
    try:
        success_url = session_data.successUrl or "https://yourdomain.com/success"
        cancel_url = session_data.cancelUrl or "https://yourdomain.com/cancel"
        
        checkout_session = stripe.checkout.Session.create(
            payment_method_types=['card'],
            line_items=[
                {
                    'price': session_data.priceId,
                    'quantity': 1,
                },
            ],
            mode='subscription',
            success_url=success_url + '?session_id={CHECKOUT_SESSION_ID}',
            cancel_url=cancel_url,
            metadata={
                'integration_type': 'background_removal_api'
            }
        )
        
        return {"id": checkout_session.id, "url": checkout_session.url}
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/create-portal-session")
async def create_portal_session(portal_data: PortalSession):
    """
    Create a Stripe Customer Portal session
    Allows customers to manage their subscription
    """
    try:
        session = stripe.billing_portal.Session.create(
            customer=portal_data.customerId,
            return_url="https://yourdomain.com/account",
        )
        
        return {"url": session.url}
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/webhook")
async def stripe_webhook(request: Request):
    """
    Handle Stripe webhooks
    Updates user subscriptions based on payment events
    """
    payload = await request.body()
    sig_header = request.headers.get('stripe-signature')
    webhook_secret = os.getenv("STRIPE_WEBHOOK_SECRET")
    
    try:
        event = stripe.Webhook.construct_event(
            payload, sig_header, webhook_secret
        )
    except ValueError:
        raise HTTPException(status_code=400, detail="Invalid payload")
    except stripe.error.SignatureVerificationError:
        raise HTTPException(status_code=400, detail="Invalid signature")
    
    # Handle the event
    if event['type'] == 'checkout.session.completed':
        session = event['data']['object']
        handle_checkout_completed(session)
    
    elif event['type'] == 'customer.subscription.updated':
        subscription = event['data']['object']
        handle_subscription_updated(subscription)
    
    elif event['type'] == 'customer.subscription.deleted':
        subscription = event['data']['object']
        handle_subscription_deleted(subscription)
    
    elif event['type'] == 'invoice.payment_succeeded':
        invoice = event['data']['object']
        handle_payment_succeeded(invoice)
    
    elif event['type'] == 'invoice.payment_failed':
        invoice = event['data']['object']
        handle_payment_failed(invoice)
    
    return {"status": "success"}

def handle_checkout_completed(session):
    """
    Handle successful checkout
    Create API key and upgrade user tier
    """
    customer_email = session.get('customer_email')
    customer_id = session.get('customer')
    subscription_id = session.get('subscription')
    
    # TODO: Create API key for customer
    # TODO: Send welcome email
    # TODO: Store customer data in database
    
    print(f"Checkout completed for {customer_email}")
    print(f"Customer ID: {customer_id}")
    print(f"Subscription ID: {subscription_id}")

def handle_subscription_updated(subscription):
    """
    Handle subscription updates (upgrades/downgrades)
    """
    customer_id = subscription.get('customer')
    status = subscription.get('status')
    items = subscription.get('items', {}).get('data', [])
    
    if items:
        price_id = items[0].get('price', {}).get('id')
        # TODO: Update user's tier based on price_id
        print(f"Subscription updated: {customer_id} -> {price_id} (Status: {status})")

def handle_subscription_deleted(subscription):
    """
    Handle subscription cancellation
    Downgrade to free tier
    """
    customer_id = subscription.get('customer')
    
    # TODO: Downgrade user to free tier
    # TODO: Send cancellation email
    
    print(f"Subscription cancelled for customer: {customer_id}")

def handle_payment_succeeded(invoice):
    """
    Handle successful recurring payment
    """
    customer_id = invoice.get('customer')
    amount_paid = invoice.get('amount_paid')
    
    # TODO: Log payment
    # TODO: Send receipt email
    
    print(f"Payment succeeded: ${amount_paid/100} from {customer_id}")

def handle_payment_failed(invoice):
    """
    Handle failed payment
    """
    customer_id = invoice.get('customer')
    
    # TODO: Send payment failed email
    # TODO: Pause API access after 3 failed attempts
    
    print(f"Payment failed for customer: {customer_id}")

@router.get("/plans")
async def get_plans():
    """
    Get all available subscription plans
    """
    try:
        plans = []
        for tier, price_id in PRICE_IDS.items():
            price = stripe.Price.retrieve(price_id)
            product = stripe.Product.retrieve(price.product)
            
            plans.append({
                "tier": tier,
                "name": product.name,
                "description": product.description,
                "price": price.unit_amount / 100,
                "currency": price.currency,
                "interval": price.recurring.interval,
                "price_id": price_id
            })
        
        return {"plans": plans}
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/subscription/{customer_id}")
async def get_subscription(customer_id: str):
    """
    Get customer's current subscription
    """
    try:
        subscriptions = stripe.Subscription.list(
            customer=customer_id,
            status='active',
            limit=1
        )
        
        if subscriptions.data:
            sub = subscriptions.data[0]
            return {
                "subscription_id": sub.id,
                "status": sub.status,
                "current_period_end": sub.current_period_end,
                "cancel_at_period_end": sub.cancel_at_period_end
            }
        
        return {"message": "No active subscription"}
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/cancel-subscription")
async def cancel_subscription(
    subscription_id: str,
    immediate: bool = False
):
    """
    Cancel a subscription
    immediate: Cancel immediately or at period end
    """
    try:
        if immediate:
            subscription = stripe.Subscription.delete(subscription_id)
        else:
            subscription = stripe.Subscription.modify(
                subscription_id,
                cancel_at_period_end=True
            )
        
        return {
            "status": "cancelled",
            "cancel_at_period_end": subscription.cancel_at_period_end,
            "current_period_end": subscription.current_period_end
        }
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
