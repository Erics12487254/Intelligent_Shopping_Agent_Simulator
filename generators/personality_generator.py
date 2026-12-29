import random


PERSONALITIES = {
    "impulsive": "Makes spontaneous purchases",
    "price_sensitive": "Pays close attention to prices",
    "variety_seeker": "Enjoys trying different products",
    "brand_loyal": "Prefers familiar brands",
    "bargain_hunter": "Actively seeks discounts",
    "cautious": "Thinks carefully before purchasing",
    "indecisive": "Struggles to choose between products",
    "curious": "Interested in unfamiliar products",
    "quality_focused": "Prioritizes product quality",
    "habitual": "Prefers familiar purchasing routines",
    "generous": "More willing to spend on others",
    "minimalist": "Prefers buying fewer products",
    "trend_follower": "Interested in popular products",
    "planner": "Prefers following a prepared shopping list",
    "opportunistic": "Takes advantage of unexpected opportunities"
}


def generate_personalities():
    return random.sample(
        list(PERSONALITIES.keys()),
        3
    )


if __name__ == "__main__":
    personalities = generate_personalities()
    print("Generated Personalities:", personalities)