# Alfred Agent 🎉

An AI-powered party planning assistant built with smolagents and Gradio.

## Overview

Alfred is a conversational agent that helps you plan superhero-themed parties, find catering services, suggest menus, and generate party themes. It's powered by LiteLLM and includes web search capabilities for real-time information.

## Features

- **Party Planning**: Complete party planning for Batman, Superman, Spider-Man, and other superhero themes
- **Catering Search**: Find local catering services based on location and budget
- **Menu Suggestions**: Get menu recommendations with dietary restriction support
- **Theme Generation**: Create custom superhero party themes with decorations and activities
- **Web Search**: Real-time web search for the latest party planning tips and ideas

## Quick Start

1. **Clone and setup**
   ```bash
   git clone https://github.com/Tewodros-Tilahun-01/AlfredAgent.git
   cd AlfredAgent
   bash setup.sh
   ```

2. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your APINEX_API_KEY
   ```

3. **Run the agent**
   ```bash
   source .venv/bin/activate
   python app.py
   ```

4. **Open the Gradio interface** in your browser (usually http://localhost:7860)

## Example Questions

- "Plan a Batman birthday party for 12 kids aged 8-10 in Gotham City with a medium budget"
- "Find the best catering service in Gotham City for a corporate gala"
- "Suggest a vegetarian menu for a superhero party with 20 guests"
- "Create a Spider-Man party theme for kids aged 5-7"

See `example_questions.txt` for more examples.

## Tech Stack

- [smolagents](https://github.com/huggingface/smolagents) - Agent framework
- [LiteLLM](https://github.com/BerriAI/litellm) - LLM provider abstraction
- [Gradio](https://www.gradio.app/) - Web UI
- DuckDuckGo - Web search

## Project Structure

```
AlfredAgent/
├── app.py                  # Main application
├── prompts.yaml           # Agent prompts and instructions
├── tools/                 # Custom agent tools
├── requirements.txt       # Python dependencies
└── example_questions.txt  # Sample queries
```

## License

MIT
