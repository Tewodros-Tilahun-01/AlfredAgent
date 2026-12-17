from smolagents import Tool


class SuperheroPartyThemeTool(Tool):
    name = "superhero_party_theme_generator"
    description = "Generates superhero-themed party ideas including decorations, activities, and costume suggestions."
    inputs = {
        "age_group": {
            "type": "string",
            "description": "Age group of party attendees (e.g., 'kids 5-8', 'teens', 'adults')"
        },
        "favorite_superhero": {
            "type": "string",
            "description": "Favorite superhero or 'any' for general superhero theme",
            "nullable": True
        }
    }
    output_type = "string"

    def forward(self, age_group: str, favorite_superhero: str = "any") -> str:
        """
        Generates superhero party theme ideas.
        
        Args:
            age_group: Age group of attendees
            favorite_superhero: Specific superhero or 'any'
            
        Returns:
            Detailed superhero party theme suggestions
        """
        hero_lower = favorite_superhero.lower()
        
        # Hero themes database
        themes = {
            "batman": ("🦇", "Black/Gold", "Bat Signal, Gotham skyline, bat balloons", 
                      "Batcave scavenger hunt, villain chase, Bat Signal craft", "Bat Symbol cake"),
            "superman": ("🦸", "Blue/Red/Yellow", "Superman logos, Metropolis skyline, phone booth", 
                        "Super strength test, cape race, reporter interviews", "Superman 'S' cake"),
            "wonder woman": ("⭐", "Red/Blue/Gold", "WW stars, golden lasso, shields", 
                           "Lasso ring toss, warrior training, tiara craft", "WW shield cake"),
            "joker": ("🃏", "Purple/Green", "Playing cards, 'Ha Ha' signs, carnival theme", 
                     "Card games, face painting, magic tricks", "Joker face cake"),
            "spider-man": ("🕷️", "Red/Blue", "Spider webs, NYC skyline, spider logos", 
                          "Web obstacle course, villain catch, mask craft", "Spider web cake"),
        }
        
        # Match hero
        theme_data = None
        for key in themes:
            if key in hero_lower or hero_lower.replace("-", "") in key.replace("-", ""):
                theme_data = themes[key]
                hero_name = key.title()
                break
        
        # Default generic theme
        if not theme_data:
            theme_data = ("🦸", "Red/Blue/Yellow", "Hero balloons, city skyline, 'POW!' signs", 
                         "Training course, scavenger hunt, mask craft", "City skyline cake")
            hero_name = favorite_superhero.title()
        
        emoji, colors, decor, activities, cake = theme_data
        
        # Build compact output
        result = f"{emoji} {hero_name.upper()} PARTY ({age_group})\n\n"
        result += f"Colors: {colors}\n\n"
        result += f"Decorations: {decor}\n\n"
        result += f"Activities: {activities}\n\n"
        result += f"Cake: {cake}\n\n"
        result += "Party Favors: Masks, capes, stickers, mini figures, certificates"
        
        return result



