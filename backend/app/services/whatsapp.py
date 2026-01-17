"""
WhatsApp Service
Generates WhatsApp links for product orders.
WhatsApp Web API allows us to create links that open WhatsApp with a pre-filled message.
"""
from urllib.parse import quote
from app.config import Config


def make_whatsapp_link(product_name, size_label=None, price=None, phone=None):
    """
    Generate a WhatsApp link for ordering a product.
    
    WhatsApp link format: https://wa.me/<PHONE>?text=<ENCODED_MESSAGE>
    
    Args:
        product_name: Name of the product
        size_label: Size/variant (e.g., "1L", "5L")
        price: Price in rupees (optional)
        phone: WhatsApp number (defaults to config)
    
    Returns:
        WhatsApp URL string
    """
    # Use phone from config if not provided
    if phone is None:
        phone = Config.BUSINESS_WHATSAPP_NUMBER
    
    # Remove any non-digit characters from phone
    phone = ''.join(filter(str.isdigit, phone))
    
    # Build the message
    message_parts = [
        f"Hi, I want to order:",
        f"Product: {product_name}"
    ]
    
    if size_label:
        message_parts.append(f"Size: {size_label}")
    
    if price:
        message_parts.append(f"Price: ₹{price}")
    
    message_parts.append("Please confirm availability and delivery.")
    
    # Join message parts
    message = "\n".join(message_parts)
    
    # URL encode the message (special characters become %XX)
    encoded_message = quote(message)
    
    # Construct WhatsApp URL
    whatsapp_url = f"https://wa.me/{phone}?text={encoded_message}"
    
    return whatsapp_url


def make_whatsapp_link_from_variant(product, variant):
    """
    Convenience function to create WhatsApp link from Product and ProductVariant objects.
    
    Args:
        product: Product model instance
        variant: ProductVariant model instance
    
    Returns:
        WhatsApp URL string
    """
    return make_whatsapp_link(
        product_name=product.name,
        size_label=variant.size_label,
        price=variant.price_rupees
    )


