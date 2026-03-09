from enum import Enum

class SortOption(Enum):
    BEST_MATCH = "text='Best Match'"
    TIME_ENDING_SOONEST = "text='Time: ending soonest'"
    TIME_NEWLY_LISTED = "text='Time: newly listed'"
    PRICE_SHIPPING_LOWEST = "text='Price + Shipping: lowest first'"
    PRICE_SHIPPING_HIGHEST = "text='Price + Shipping: highest first'"
    DISTANCE_NEAREST = "text='Distance: nearest first'"

class ShippingOption(Enum):
    ARRIVES_IN_2_4_DAYS = "text='Arrives in 2-4 days'"
    FREE_INTERNATIONAL_SHIPPING = "text='Free International Shipping'"
    LOCAL_PICKUP = "text='Local Pickup'"
