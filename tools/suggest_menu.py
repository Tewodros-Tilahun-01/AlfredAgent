from smolagents import Tool


class SimpleTool(Tool):
    name = "suggest_menu"
    description = "Suggests menu items based on party theme, dietary restrictions, and number of guests."
    inputs = {
        "theme": {
            "type": "string",
            "description": "The party theme (e.g., 'superhero', 'princess', 'sports')"
        },
        "dietary_restrictions": {
            "type": "string",
            "description": "Any dietary restrictions to consider (e.g., 'vegetarian', 'gluten-free', 'none')"
        },
        "num_guests": {
            "type": "integer",
            "description": "Number of guests attending"
        }
    }
    output_type = "string"

    def forward(self, theme: str, dietary_restrictions: str, num_guests: int) -> str:
        """
        Suggests menu items for a party.
        
        Args:
            theme: The party theme
            dietary_restrictions: Any dietary restrictions
            num_guests: Number of guests
            
        Returns:
            Suggested menu as a string
        """
        menu = f"Menu Suggestions for {theme.title()} Party ({num_guests} guests)\n"
        menu += f"Dietary Considerations: {dietary_restrictions}\n\n"
        
        # Base suggestions
        menu += "Main Dishes:\n"
        if "vegetarian" in dietary_restrictions.lower():
            menu += "- Veggie pizza slices\n"
            menu += "- Pasta primavera\n"
            menu += "- Vegetable wraps\n"
        else:
            menu += "- Mini pizzas (mixed toppings)\n"
            menu += "- Chicken nuggets\n"
            menu += "- Sandwiches (various)\n"
        
        menu += "\nSides:\n"
        menu += "- Fresh fruit platter\n"
        menu += "- Vegetable sticks with dip\n"
        menu += "- Chips and salsa\n"
        
        menu += "\nDesserts:\n"
        menu += f"- Themed birthday cake ({theme})\n"
        menu += "- Ice cream cups\n"
        menu += "- Cookies\n"
        
        menu += "\nBeverages:\n"
        menu += "- Juice boxes\n"
        menu += "- Water bottles\n"
        menu += "- Lemonade\n"
        
        # Quantity estimates
        servings = num_guests * 1.5  # Account for some extra
        menu += f"\nEstimated quantities needed: Plan for approximately {int(servings)} servings\n"
        
        return menu
