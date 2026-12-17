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
        theme_lower = theme.lower()
        is_veggie = "vegetarian" in dietary_restrictions.lower()
        
        # Batman/Gotham themed
        if "batman" in theme_lower or "gotham" in theme_lower:
            mains = "'Dark Knight' Sliders, 'Batcave BBQ' Wings, 'Wayne Manor' Wellingtons" if not is_veggie else "'Bat Signal' Bean Sliders, 'Gotham Garden' Veggie Wraps, 'Alfred's Secret' Mushroom Wellington"
            sides = "'Bat Signal' Tapenade, 'Utility Belt' Potato Skins, 'Batmobile' Bean Dip"
            desserts = "Bat Symbol Cake, 'Batcave' Lava Cakes, 'Two-Face' Cookies"
            drinks = "'Bat Fuel' Black Lemonade, 'Gotham Fog' Smoothies, 'Penguin's Punch'"
        
        # Superhero themed
        elif "superhero" in theme_lower or "hero" in theme_lower:
            mains = "'Super Strength' Sliders, 'Power Punch' Chicken, 'Hero's Choice' Burgers" if not is_veggie else "'Super Power' Veggie Burgers, 'Hero's Shield' Falafel, 'Fortress of Spinach' Lasagna"
            sides = "'Super Fuel' Energy Bites, 'Shield' Chips & Salsa, 'Lightning Bolts' Cheese Sticks"
            desserts = "Superhero Logo Cookies, 'Power Up' Cake Pops, Hero Ice Cream"
            drinks = "'Super Juice' Mix, 'Hero Fuel' Smoothies, 'Metropolis Punch'"
        
        # Generic party
        else:
            mains = "Mini pizzas, Chicken nuggets, Sandwiches" if not is_veggie else "Veggie pizzas, Pasta primavera, Vegetable wraps"
            sides = "Fruit platter, Veggie sticks with dip, Chips & salsa"
            desserts = f"{theme.title()} cake, Ice cream cups, Cookies"
            drinks = "Juice boxes, Water bottles, Lemonade"
        
        servings = int(num_guests * 1.5)
        budget_low = num_guests * 15
        budget_high = num_guests * 25
        
        result = f"Menu for {theme.title()} Party ({num_guests} guests)\n"
        result += f"Dietary: {dietary_restrictions}\n\n"
        result += f"Mains: {mains}\n\n"
        result += f"Sides: {sides}\n\n"
        result += f"Desserts: {desserts}\n\n"
        result += f"Drinks: {drinks}\n\n"
        result += f"Servings needed: ~{servings} | Budget: ${budget_low}-${budget_high}"
        
        return result
