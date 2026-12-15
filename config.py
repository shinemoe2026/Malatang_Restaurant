"""Restaurant configuration and price calculation."""

from decimal import Decimal


#2 Define restaurant business constants.

PRICE_PER_100G = Decimal("3.00")
MAX_PAGERS = 30

#3 Define the available soup and salad options.

menu_names = [
    "Spicy Beef Bone Soup",
    "Tom Yum Soup",
    "Mala Salad",
    "Regular Beef Bone Soup",
    "Tomato Soup",
    "Mushroom Soup",
    "Chicken Soup"
]

# Define the available spice levels.

spice_levels = [
    "Light spicy",
    "Medium spicy",
    "High spicy",
    "Extra extra spicy"
]

#5
def calculate_price(weight, rate):
    """Calculate the total food price based on weight."""

    # Validate that the food weight is positive.
    if not weight.is_finite() or weight <= 0:
        raise ValueError("Weight must be positive.")

    # Calculate the price based on the rate per 100 grams.
    return (weight / 100) * rate