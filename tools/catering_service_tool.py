from smolagents import Tool


class SimpleTool(Tool):
    name = "catering_service"
    description = "Finds and suggests catering services based on location and party requirements."
    inputs = {
        "location": {
            "type": "string",
            "description": "The city or area where catering service is needed"
        },
        "party_type": {
            "type": "string",
            "description": "Type of party (e.g., 'birthday', 'corporate', 'wedding')"
        },
        "budget": {
            "type": "string",
            "description": "Budget range (e.g., 'low', 'medium', 'high')"
        }
    }
    output_type = "string"

    def forward(self, location: str, party_type: str, budget: str) -> str:
        """
        Suggests catering services based on requirements.
        
        Args:
            location: Location where service is needed
            party_type: Type of party
            budget: Budget range
            
        Returns:
            List of suggested catering services
        """
        location_lower = location.lower()
        
        # Gotham/Batman locations
        gotham_caterers = {
            "low": [
                ("Falcone's Family Kitchen", "Italian family-style", "$15-20", "⭐4.2"),
                ("Iceberg Lounge Catering", "Cocktails & finger foods", "$18-25", "⭐4.0"),
                ("Gotham Diner Service", "Classic American comfort", "$12-18", "⭐4.5")
            ],
            "medium": [
                ("Wayne Enterprises Catering", "Corporate & sophisticated", "$30-45", "⭐4.8"),
                ("Gotham Garden Club", "Organic themed menus", "$28-38", "⭐4.6"),
                ("Maroni's Trattoria", "Upscale Italian", "$25-35", "⭐4.4")
            ],
            "high": [
                ("Wayne Manor Private Chef", "White-glove service", "$80-120", "⭐5.0"),
                ("Gotham Grand Hotel", "Luxury five-star", "$60-90", "⭐4.9"),
                ("Vesper Martini Co.", "Molecular gastronomy", "$70-100", "⭐4.7")
            ]
        }
        
        # Regular locations
        regular_caterers = {
            "low": [
                ("Local Pizza Company", "Pizza & casual", "$10-15", "⭐4.2"),
                ("Sandwich Delight", "Platters & buffets", "$12-18", "⭐4.0")
            ],
            "medium": [
                ("Party Perfect Catering", "Full-service parties", "$20-30", "⭐4.5"),
                ("Celebration Cuisine", "Themed menus", "$25-35", "⭐4.3")
            ],
            "high": [
                ("Elite Events Catering", "Premium custom menus", "$40-60", "⭐4.7"),
                ("Gourmet Gatherings", "Upscale with servers", "$50-75", "⭐4.6")
            ]
        }
        
        # Check if Gotham-related
        is_gotham = any(x in location_lower for x in ["gotham", "wayne", "arkham", "metropolis", "central city"])
        caterers = gotham_caterers if is_gotham else regular_caterers
        budget_key = budget.lower() if budget.lower() in caterers else "medium"
        
        result = f"Catering for {location} - {party_type.title()} ({budget.title()} budget)\n\n"
        
        for name, specialty, price, rating in caterers[budget_key]:
            result += f"• {name} {rating}\n  {specialty} | {price}/person\n\n"
        
        return result
