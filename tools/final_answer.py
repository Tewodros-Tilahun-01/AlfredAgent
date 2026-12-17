from smolagents import Tool


class FinalAnswerTool(Tool):
    name = "final_answer"
    description = "Provides the final answer to the user's query after gathering all necessary information."
    inputs = {
        "answer": {
            "type": "string",
            "description": "The complete final answer to provide to the user"
        }
    }
    output_type = "string"

    def forward(self, answer: str) -> str:
        """
        Returns the final answer to the user.
        
        Args:
            answer: The final answer string
            
        Returns:
            The formatted final answer
        """
        return f"FINAL ANSWER:\n\n{answer}"
