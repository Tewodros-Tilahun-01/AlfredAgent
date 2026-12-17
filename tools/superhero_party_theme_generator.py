from smolagents import Tool
import random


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
        theme = f"Superhero Party Theme Generator\n"
        theme += f"Age Group: {age_group}\n"
        theme += f"Featured Hero: {favorite_superhero.title()}\n\n"
        
        # Color schemes based on hero
        color_schemes = {
            "spider-man": ["red", "blue", "black"],
            "batman": ["black", "yellow", "gray"],
            "superman": ["blue", "red", "yellow"],
            "wonder woman": ["red", "blue", "gold"],
            "hulk": ["green", "purple"],
            "iron man": ["red", "gold"],
            "any": ["red", "blue", "yellow", "silver"]
        }
        
        hero_key = favorite_superhero.lower() if favorite_superhero.lower() in color_schemes else "any"
        colors = color_schemes[hero_key]
        
        theme += "🎨 COLOR SCHEME:\n"
        theme += f"Primary colors: {', '.join(colors)}\n\n"
        
        theme += "🎈 DECORATIONS:\n"
        theme += "- Superhero balloons and banners\n"
        theme += "- City skyline backdrop\n"
        theme += "- 'POW!', 'BAM!', 'WHAM!' comic book signs\n"
        theme += "- Superhero cutouts and posters\n"
        theme += "- Lightning bolt and star decorations\n"
        theme += f"- {favorite_superhero.title()} themed tableware\n\n"
        
        theme += "🎮 ACTIVITIES:\n"
        theme += "- Superhero training course (obstacle course)\n"
        theme += "- 'Save the City' scavenger hunt\n"
        theme += "- Design your own superhero mask craft\n"
        theme += "- Superhero trivia quiz\n"
        theme += "- 'Pin the emblem on the hero' game\n"
        theme += "- Photo booth with superhero props\n\n"
        
        theme += "👕 COSTUME IDEAS:\n"
        theme += "- Capes and masks (provide as party favors)\n"
        theme += f"- {favorite_superhero.title()} costumes\n"
        theme += "- DIY superhero shirts\n"
        theme += "- Superhero accessories (wristbands, belts)\n\n"
        
        theme += "🎁 PARTY FAVORS:\n"
        theme += "- Mini superhero figures\n"
        theme += "- Comic books\n"
        theme += "- Superhero stickers\n"
        theme += "- Masks and capes\n"
        theme += "- 'Hero training certificate'\n\n"
        
        theme += "🎂 CAKE IDEAS:\n"
        theme += f"- {favorite_superhero.title()} themed cake\n"
        theme += "- City skyline cake\n"
        theme += "- Comic book style cake with action words\n"
        theme += "- Superhero emblem shaped cake\n\n"
        
        theme += "💡 SPECIAL TOUCHES:\n"
        theme += "- Create 'superhero names' for each guest\n"
        theme += "- Play superhero movie soundtracks\n"
        theme += "- Set up a 'hero headquarters' photo area\n"
        theme += "- Give out 'superhero awards' at the end\n"
        
        return theme
