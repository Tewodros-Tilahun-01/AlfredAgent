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
        result = f"Catering Service Recommendations for {location}\n"
        result += f"Party Type: {party_type.title()}\n"
        result += f"Budget: {budget.title()}\n\n"
        
        # Sample recommendations (in a real implementation, this would query a database or API)
        services = []
        
        if budget.lower() == "low":
            services = [
                {
                    "name": "Local Pizza Company",
                    "specialty": "Pizza parties and casual catering",
                    "price_range": "$10-15 per person",
                    "contact": "Contact via local directory"
                },
                {
                    "name": "Sandwich Delight Catering",
                    "specialty": "Sandwich platters and simple buffets",
                    "price_range": "$12-18 per person",
                    "contact": "Search online for local options"
                }
            ]
        elif budget.lower() == "medium":
            services = [
                {
                    "name": "Party Perfect Catering",
                    "specialty": "Full-service party catering",
                    "price_range": "$20-30 per person",
                    "contact": "Check local catering directories"
                },
                {
                    "name": "Celebration Cuisine",
                    "specialty": "Themed party menus",
                    "price_range": "$25-35 per person",
                    "contact": "Search online for local providers"
                }
            ]
        else:  # high budget
            services = [
                {
                    "name": "Elite Events Catering",
                    "specialty": "Premium catering with custom menus",
                    "price_range": "$40-60 per person",
                    "contact": "Professional catering services"
                },
                {
                    "name": "Gourmet Gatherings",
                    "specialty": "Upscale party catering with servers",
                    "price_range": "$50-75 per person",
                    "contact": "High-end catering providers"
                }
            ]
        
        for idx, service in enumerate(services, 1):
            result += f"{idx}. {service['name']}\n"
            result += f"   Specialty: {service['specialty']}\n"
            result += f"   Price Range: {service['price_range']}\n"
            result += f"   Contact: {service['contact']}\n\n"
        
        result += "Note: These are general recommendations. Please search online or consult local directories "
        result += f"for specific catering services in {location}.\n"
        
        return result
