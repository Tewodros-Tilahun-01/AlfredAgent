# How the Agent Works - Deep Dive from Start to Finish

**A complete walkthrough of what happens when you run the agent, from startup to answering a question.**

---

## **🚀 PHASE 1: STARTUP - What Happens When You Run `python app.py`**

### **Step 1: Python Loads the File**

```python
python app.py
```

Python interpreter starts, reads `app.py` from top to bottom.

---

### **Step 2: Imports are Loaded**

```python
import yaml
import os
from dotenv import load_dotenv
from smolagents import GradioUI, CodeAgent, LiteLLMModel
```

**What happens:**
1. Python loads the `yaml` module (built-in)
2. Python loads the `os` module (built-in)
3. Python loads `dotenv` package (installed)
4. Python loads `smolagents` package (installed)
   - Inside smolagents, it loads:
     - `GradioUI` class (creates web interface)
     - `CodeAgent` class (the AI agent brain)
     - `LiteLLMModel` class (connects to AI models)

**At this point:** All the code libraries are loaded into memory, ready to use.

---

### **Step 3: Load Environment Variables**

```python
load_dotenv()
```

**What happens:**
1. Function looks for `.env` file in current directory
2. Reads the file line by line
3. For each line like `APINEX_API_KEY=sk-abc123`, it:
   - Extracts the key: `APINEX_API_KEY`
   - Extracts the value: `sk-abc123`
   - Sets environment variable: `os.environ['APINEX_API_KEY'] = 'sk-abc123'`

**Result:** Your API key is now in memory as an environment variable.

---

### **Step 4: Get Current Directory**

```python
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
```

**What happens:**
1. `__file__` → `/home/teddy/code/CY/AlfredAgent/app.py`
2. `os.path.abspath(__file__)` → converts to absolute path (already absolute)
3. `os.path.dirname(...)` → removes filename → `/home/teddy/code/CY/AlfredAgent`
4. Store in variable `CURRENT_DIR`

**Result:** We know where the project folder is.

---

### **Step 5: Import Tools**

```python
from tools.web_search import DuckDuckGoSearchTool as WebSearch
from tools.visit_webpage import VisitWebpageTool as VisitWebpage
...
```

**What happens:**
1. Python looks for `tools/web_search.py` file
2. Executes that file
3. Finds the `DuckDuckGoSearchTool` class definition
4. Imports it and renames to `WebSearch`
5. Repeats for all 6 tools

**Result:** All tool classes are loaded and ready to instantiate.

---

### **Step 6: Create Model Connection**

```python
model = LiteLLMModel(
    model_id='openai/free/deepseek-v4-flash-0731',
    api_base='https://api.apinex.bond/v1',
    api_key=os.getenv('APINEX_API_KEY', 'your-api-key'),
    temperature=0.3,
    max_tokens=800,
)
```

**What happens inside `LiteLLMModel.__init__()`:**

1. **Store parameters:**
   ```python
   self.model_id = 'openai/free/deepseek-v4-flash-0731'
   self.api_base = 'https://api.apinex.bond/v1'
   self.api_key = os.environ['APINEX_API_KEY']  # Retrieved from env
   self.temperature = 0.3
   self.max_tokens = 800
   ```

2. **Parse model_id:**
   - Sees `openai/` prefix → "Use OpenAI-compatible API"
   - Model name: `free/deepseek-v4-flash-0731`

3. **Configure HTTP client:**
   - Sets up requests to send to `https://api.apinex.bond/v1`
   - Adds `Authorization: Bearer sk-abc123` header

4. **Store for later:**
   - Doesn't make any API calls yet
   - Just stores configuration

**Result:** Model object is ready, but hasn't contacted the API yet.

---

### **Step 7: Instantiate Tools**

```python
web_search = WebSearch()
visit_webpage = VisitWebpage()
suggest_menu = SuggestMenu()
catering_service_tool = CateringServiceTool()
superhero_party_theme_generator = SuperheroPartyThemeGenerator()
final_answer = FinalAnswer()
```

**What happens for each tool (using `web_search` as example):**

1. **Call `WebSearch()` constructor:**
   ```python
   class DuckDuckGoSearchTool(Tool):
       name = "web_search"
       description = "Searches the web..."
       inputs = {...}
       output_type = "string"
   ```

2. **Inherits from `Tool` base class:**
   - `Tool.__init__()` is called automatically
   - Validates that `name`, `description`, `inputs`, `output_type` exist
   - Stores them as attributes

3. **Creates tool object:**
   ```python
   web_search.name → "web_search"
   web_search.description → "Searches the web..."
   web_search.inputs → {"query": {"type": "string", ...}}
   web_search.forward → <function>
   ```

**Result:** 6 tool objects are created and stored in memory.

---

### **Step 8: Load Prompts**

```python
with open(os.path.join(CURRENT_DIR, "prompts.yaml"), 'r') as stream:
    prompt_templates = yaml.safe_load(stream)
```

**What happens:**

1. **Construct file path:**
   ```
   /home/teddy/code/CY/AlfredAgent + prompts.yaml
   = /home/teddy/code/CY/AlfredAgent/prompts.yaml
   ```

2. **Open file:**
   - Opens file in read mode (`'r'`)
   - Creates file object named `stream`

3. **Parse YAML:**
   ```python
   yaml.safe_load(stream)
   ```
   - Reads entire file content
   - Parses YAML syntax
   - Converts to Python dictionary

4. **Result structure:**
   ```python
   prompt_templates = {
       'system_prompt': 'You are Alfred Pennyworth...',
       'planning': {
           'initial_plan': '...',
           'initial_facts': '...',
           ...
       },
       'managed_agent': {...},
       'final_answer': {...}
   }
   ```

**Result:** All prompts are loaded as a nested dictionary in memory.

---

### **Step 9: Create the Agent (THE BIG ONE)**

```python
agent = CodeAgent(
    model=model,
    tools=[web_search, visit_webpage, ...],
    managed_agents=[],
    max_steps=10,
    verbosity_level=2,
    planning_interval=None,
    name="Alfred",
    description="Expert party planning assistant",
    prompt_templates=prompt_templates
)
```

**What happens inside `CodeAgent.__init__()`:**

#### **9.1 Validate Prompt Templates**

```python
# From smolagents/agents.py line 318
required_keys = {
    'system_prompt',
    'planning': ['initial_plan', 'initial_facts', ...],
    'managed_agent': ['task', 'report'],
    'final_answer': ['pre_messages', 'post_messages']
}

for key in required_keys:
    assert key in prompt_templates, f"Missing: {key}"
```

**Checks:** All required prompt keys exist. If not → Error (we fixed this earlier!)

---

#### **9.2 Store Basic Attributes**

```python
self.name = "Alfred"
self.description = "Expert party planning assistant"
self.max_steps = 10
self.verbosity_level = 2
self.planning_interval = None
```

---

#### **9.3 Store Model**

```python
self.model = model  # The LiteLLMModel object we created
```

---

#### **9.4 Process Tools**

```python
self.tools = {}
for tool in tools:  # Loop through [web_search, visit_webpage, ...]
    self.tools[tool.name] = tool
```

**Result:**
```python
self.tools = {
    'web_search': <WebSearch object>,
    'visit_webpage': <VisitWebpage object>,
    'suggest_menu': <SuggestMenu object>,
    'catering_service': <CateringServiceTool object>,
    'superhero_party_theme_generator': <SuperheroPartyThemeTool object>
}
```

**Note:** `final_answer` is handled specially (not added to tools dict).

---

#### **9.5 Compile System Prompt with Tools**

```python
# Insert tool descriptions into system prompt template
system_prompt = prompt_templates['system_prompt']

# Replace {%- for tool in tools.values() %} with actual tool list
tool_list = ""
for tool in self.tools.values():
    tool_list += f"- {tool.name}: {tool.description}\n"
    tool_list += f"    Takes inputs: {tool.inputs}\n"
    tool_list += f"    Returns: {tool.output_type}\n"

final_system_prompt = system_prompt.replace(
    "{%- for tool in tools.values() %}...{%- endfor %}",
    tool_list
)
```

**Result:** System prompt now has the actual tool list baked in:
```
Available tools:
- web_search: Searches the web using DuckDuckGo...
    Takes inputs: {'query': {'type': 'string', ...}}
    Returns: string
- visit_webpage: Visits a webpage...
    ...
```

---

#### **9.6 Initialize Memory**

```python
self.memory = []  # Empty list to store conversation
self.logs = []    # Empty list to store execution logs
self.state = {}   # Empty dict to store variables between steps
```

**Purpose:**
- `memory` - Stores all messages (user, agent, tool results)
- `logs` - Stores execution details for debugging
- `state` - Stores Python variables between code executions

---

#### **9.7 Setup Code Executor**

```python
self.python_executor = PythonInterpreter(
    authorized_imports=['math', 'numpy', 'pandas', ...]
)
```

**What this does:** Creates a sandboxed Python environment where:
- Agent's code will execute
- Only safe imports allowed
- Variables persist between executions
- Tools are injected as functions

---

**Result after Step 9:** Agent is fully initialized and ready!

```python
agent = CodeAgent object with:
    - name: "Alfred"
    - model: LiteLLMModel (connected to DeepSeek)
    - tools: {5 tools}
    - prompts: {all templates}
    - memory: []
    - state: {}
    - executor: PythonInterpreter()
```

---

### **Step 10: Launch Web Interface**

```python
if __name__ == "__main__":
    GradioUI(agent).launch()
```

**What happens:**

1. **Create GradioUI:**
   ```python
   ui = GradioUI(agent)
   ```
   - Stores reference to agent
   - Creates chat interface layout
   - Sets up event handlers

2. **Call `.launch()`:**
   ```python
   ui.launch()
   ```
   - Starts web server on port 7860
   - Opens browser to http://127.0.0.1:7860
   - Displays chat interface
   - Waits for user input

**What you see:**
```
Running on local URL:  http://127.0.0.1:7860
```

Browser opens with a chat box ready for input.

---

## **🗣️ PHASE 2: USER INTERACTION - What Happens When You Ask a Question**

### **User Types:**
```
Plan a Batman birthday party for 12 kids aged 8-10 in Gotham City with a medium budget
```

**Presses Enter** ↓

---

### **Step 11: Gradio Captures Input**

**What happens in GradioUI code:**

```python
def on_submit(user_message):
    # user_message = "Plan a Batman birthday party..."
    
    # Add to chat history
    chat_history.append({"role": "user", "content": user_message})
    
    # Call agent
    result = agent.run(user_message)
    
    # Add agent's response to chat
    chat_history.append({"role": "assistant", "content": result})
    
    # Update UI
    return chat_history
```

---

### **Step 12: Agent.run() is Called**

```python
result = agent.run("Plan a Batman birthday party...")
```

**Inside `CodeAgent.run()`:**

#### **12.1 Add User Message to Memory**

```python
self.memory.append({
    "role": "user",
    "content": "Plan a Batman birthday party for 12 kids aged 8-10 in Gotham City with a medium budget"
})
```

**Memory now:**
```python
[
    {
        "role": "user",
        "content": "Plan a Batman birthday party..."
    }
]
```

---

#### **12.2 Initialize Step Counter**

```python
step_count = 0
max_steps = 10
```

---

#### **12.3 Enter Main Loop**

```python
while step_count < max_steps:
    step_count += 1
    
    # Execute one step
    result = self._step()
    
    # Check if done
    if result.is_final:
        break
```

**This is the agent's reasoning loop!**

---

## **🧠 PHASE 3: AGENT REASONING LOOP**

### **Step 13: First Step - Generate Response**

#### **13.1 Build Prompt for LLM**

**Agent constructs the full prompt:**

```python
messages = []

# 1. System prompt (Alfred's personality)
messages.append({
    "role": "system",
    "content": self.system_prompt  # "You are Alfred Pennyworth..."
})

# 2. Conversation history
for msg in self.memory:
    messages.append(msg)

# Result:
messages = [
    {
        "role": "system",
        "content": "You are Alfred Pennyworth, the loyal and distinguished butler...
                    
                    Available tools:
                    - web_search: Searches the web...
                    - suggest_menu: Suggests menu items...
                    ...
                    
                    Rules to follow:
                    1. Always provide 'Thought:' and 'Code:'
                    ..."
    },
    {
        "role": "user",
        "content": "Plan a Batman birthday party for 12 kids aged 8-10 in Gotham City with a medium budget"
    }
]
```

---

#### **13.2 Call the LLM API**

```python
response = self.model.generate(messages)
```

**Inside `LiteLLMModel.generate()`:**

1. **Prepare API request:**
   ```python
   payload = {
       "model": "free/deepseek-v4-flash-0731",
       "messages": messages,
       "temperature": 0.3,
       "max_tokens": 800
   }
   ```

2. **Make HTTP POST request:**
   ```python
   response = requests.post(
       "https://api.apinex.bond/v1/chat/completions",
       headers={"Authorization": f"Bearer {self.api_key}"},
       json=payload
   )
   ```

3. **Wait for response** (takes 2-5 seconds)

4. **Parse response:**
   ```python
   data = response.json()
   llm_output = data['choices'][0]['message']['content']
   ```

---

#### **13.3 LLM Returns Response**

**LLM output:**
```
Thought: A Batman birthday party for twelve young guests in Gotham City—quite the undertaking, but nothing too taxing for Wayne Manor standards. I shall begin by generating a superhero-themed party plan suitable for children aged eight to ten, then arrange suitable catering within a medium budget.

Code:
```py
theme_plan = superhero_party_theme_generator(age_group="kids 8-10", favorite_superhero="Batman")
print(theme_plan)
```<end_code>
```

**Agent receives this text back.**

---

#### **13.4 Parse the Response**

**Agent parses the LLM output:**

```python
# Extract the code block
import re
pattern = r'```py\n(.*?)\n```<end_code>'
match = re.search(pattern, llm_output, re.DOTALL)

if match:
    code = match.group(1)
    # code = "theme_plan = superhero_party_theme_generator(age_group=\"kids 8-10\", favorite_superhero=\"Batman\")\nprint(theme_plan)"
```

---

#### **13.5 Prepare Code for Execution**

**Agent injects tools as functions:**

```python
# Create a namespace with tools
namespace = {
    'web_search': self.tools['web_search'].forward,
    'visit_webpage': self.tools['visit_webpage'].forward,
    'suggest_menu': self.tools['suggest_menu'].forward,
    'catering_service': self.tools['catering_service_tool'].forward,
    'superhero_party_theme_generator': self.tools['superhero_party_theme_generator'].forward,
    'final_answer': self._final_answer_wrapper,
}

# Add previously saved variables
namespace.update(self.state)
```

**Result:**
```python
namespace = {
    'web_search': <function>,
    'visit_webpage': <function>,
    'suggest_menu': <function>,
    'catering_service': <function>,
    'superhero_party_theme_generator': <function>,
    'final_answer': <function>,
    # State is empty on first step
}
```

---

#### **13.6 Execute the Code**

```python
exec(code, namespace)
```

**What happens:**

1. **Python executes:**
   ```python
   theme_plan = superhero_party_theme_generator(age_group="kids 8-10", favorite_superhero="Batman")
   ```

2. **Calls the tool:**
   - `superhero_party_theme_generator` → Points to `SuperheroPartyThemeTool.forward()`
   - Calls: `SuperheroPartyThemeTool.forward(age_group="kids 8-10", favorite_superhero="Batman")`

3. **Tool executes:**
   ```python
   def forward(self, age_group, favorite_superhero):
       hero_lower = "batman"
       # Find Batman in themes dict
       theme_data = ("🦇", "Black/Gold", "Bat Signal, Gotham skyline, bat balloons", ...)
       # Build output
       result = "🦇 BATMAN PARTY (kids 8-10)\n\nColors: Black/Gold\n..."
       return result
   ```

4. **Return value stored:**
   ```python
   theme_plan = "🦇 BATMAN PARTY (kids 8-10)\n\nColors: Black/Gold\n..."
   ```

5. **Execute print:**
   ```python
   print(theme_plan)
   ```
   - Output captured: `"🦇 BATMAN PARTY (kids 8-10)\n\nColors: Black/Gold\n..."`

---

#### **13.7 Save State**

```python
# Save all variables from namespace back to state
self.state = {
    'theme_plan': "🦇 BATMAN PARTY (kids 8-10)..."
}
```

**Why?** So the next step can access `theme_plan` variable!

---

#### **13.8 Add Observation to Memory**

```python
self.memory.append({
    "role": "assistant",
    "content": llm_output  # The full Thought + Code
})

self.memory.append({
    "role": "system",
    "name": "observation",
    "content": "Execution logs:\n🦇 BATMAN PARTY (kids 8-10)\n\nColors: Black/Gold\n...\n\nOut: None"
})
```

**Memory now:**
```python
[
    {"role": "user", "content": "Plan a Batman birthday party..."},
    {"role": "assistant", "content": "Thought: A Batman birthday party...\n\nCode:\n..."},
    {"role": "system", "name": "observation", "content": "Execution logs:\n🦇 BATMAN PARTY..."}
]
```

---

#### **13.9 Check if Done**

```python
if 'final_answer' in code:
    is_final = True
else:
    is_final = False
```

**Code doesn't have `final_answer()`, so continue to next step!**

---

### **Step 14: Second Step**

**Loop continues:** `step_count = 2`

#### **14.1 Build Prompt Again**

```python
messages = [
    {"role": "system", "content": "You are Alfred Pennyworth..."},
    {"role": "user", "content": "Plan a Batman birthday party..."},
    {"role": "assistant", "content": "Thought: A Batman birthday...\n\nCode:\n..."},
    {"role": "system", "name": "observation", "content": "Execution logs:\n🦇 BATMAN PARTY..."}
]
```

**Now the LLM can see:**
- Original task
- What it did in step 1
- The result from step 1

---

#### **14.2 Call LLM Again**

```python
response = self.model.generate(messages)
```

**LLM thinks:**
> "I already got the theme. Now I need catering and menu."

**LLM returns:**
```
Thought: Excellent theme plan. Now I need to secure catering in Gotham City and a themed menu for twelve young guests.

Code:
```py
catering = catering_service(location="Gotham City", party_type="birthday", budget="medium")
print(catering)
```
```py
menu = suggest_menu(theme="superhero", dietary_restrictions="none", num_guests=12)
print(menu)
```
```

---

#### **14.3 Execute Code**

**Two tool calls!**

1. **Execute `catering_service(...)`:**
   - Checks if "gotham" in location → Yes
   - Returns Gotham caterers for medium budget
   - Prints result

2. **Execute `suggest_menu(...)`:**
   - Checks if "batman" in theme → No ("superhero")
   - Returns superhero menu (generic)
   - Prints result

**Captured output:**
```
Catering for Gotham City - Birthday (Medium budget)
• Wayne Enterprises Catering ⭐4.8
...

Menu for Superhero Party (12 guests)
...
```

---

#### **14.4 Save State**

```python
self.state = {
    'theme_plan': "🦇 BATMAN PARTY...",
    'catering': "Catering for Gotham City...",
    'menu': "Menu for Superhero Party..."
}
```

---

#### **14.5 Add to Memory**

```python
self.memory.append({"role": "assistant", "content": "Thought: Excellent theme...\n\nCode:\n..."})
self.memory.append({"role": "system", "name": "observation", "content": "Execution logs:\nCatering...\n\nMenu..."})
```

---

#### **14.6 Check if Done**

No `final_answer()` → Continue to step 3!

---

### **Step 15: Third Step (Final)**

#### **15.1 Build Prompt**

```python
messages = [
    system prompt,
    user message,
    step 1 response,
    step 1 observation,
    step 2 response,
    step 2 observation
]
```

**LLM now sees:**
- Original task
- Theme from step 1
- Catering and menu from step 2

---

#### **15.2 Call LLM**

**LLM thinks:**
> "I have all the info. Time to give final answer!"

**LLM returns:**
```
Thought: I now have the theme, the caterers and the menu. Let me assemble the complete plan...

Code:
```py
final_answer("""Very good, Sir — one Batman birthday party for twelve young guests...""")
```<end_code>
```

---

#### **15.3 Execute Code**

```python
final_answer("""Very good, Sir — one Batman birthday party...""")
```

**What `final_answer()` does:**

```python
def _final_answer_wrapper(answer):
    self.final_answer_text = answer
    self.is_done = True
    return answer
```

**Sets flags:**
- `self.final_answer_text = "Very good, Sir — one Batman..."`
- `self.is_done = True`

---

#### **15.4 Check if Done**

```python
if self.is_done:
    break  # Exit the loop!
```

**Loop exits!**

---

### **Step 16: Return Final Answer**

```python
def run(self, task):
    # ... loop finished ...
    
    return self.final_answer_text
```

**Returns:**
```
"Very good, Sir — one Batman birthday party for twelve young guests, aged eight to ten, in Gotham City, on a medium budget.

THEME & DECOR
Colours: black and gold..."
```

---

### **Step 17: Display in UI**

**Back in GradioUI:**

```python
result = agent.run(user_message)
# result = "Very good, Sir..."

chat_history.append({"role": "assistant", "content": result})

return chat_history  # Updates the UI
```

**You see:** Alfred's full response in the chat!

---

## **💾 DOES IT SAVE THE CONVERSATION?**

### **During the Session:**

**YES** - In memory:
```python
agent.memory = [
    {"role": "user", "content": "Plan a Batman party..."},
    {"role": "assistant", "content": "Thought: A Batman party...\n\nCode:\n..."},
    {"role": "system", "name": "observation", "content": "Execution logs:\n..."},
    {"role": "assistant", "content": "Thought: Excellent theme...\n\nCode:\n..."},
    {"role": "system", "name": "observation", "content": "Execution logs:\n..."},
    {"role": "assistant", "content": "Thought: I now have the theme...\n\nCode:\n..."},
]
```

This stays in memory **while the app is running**.

---

### **Between Sessions:**

**NO** - By default:
- When you close the app, memory is lost
- Next time you run `python app.py`, it starts fresh
- No persistent storage

---

### **How to Save Conversations:**

**Option 1: Add File Logging**

```python
# In app.py
import json

class PersistentCodeAgent(CodeAgent):
    def run(self, task):
        result = super().run(task)
        
        # Save to file
        with open('conversation_log.json', 'a') as f:
            json.dump({
                'task': task,
                'memory': self.memory,
                'result': result
            }, f)
            f.write('\n')
        
        return result
```

**Option 2: Use Langfuse (Already in requirements)**

```python
from langfuse import Langfuse

langfuse = Langfuse()

# After each run
langfuse.trace(
    name="Alfred Agent",
    input=task,
    output=result,
    metadata={"memory": agent.memory}
)
```

**Option 3: Use OpenTelemetry (Already in requirements)**

The packages `opentelemetry-sdk` and `openinference-instrumentation-smolagents` can automatically log all agent activity.

---

## **🧩 WHAT IS SMOLAGENTS DOING?**

### **Core Responsibilities:**

1. **CodeAgent Class:**
   - Manages conversation memory
   - Implements the reasoning loop
   - Parses LLM responses to extract code
   - Executes code in sandboxed environment
   - Injects tools as callable functions
   - Handles errors and retries

2. **Tool Base Class:**
   - Defines interface all tools must follow
   - Validates tool definitions
   - Provides consistent calling mechanism

3. **LiteLLMModel Class:**
   - Abstracts different AI APIs (OpenAI, Anthropic, DeepSeek, etc.)
   - Handles authentication
   - Formats requests
   - Parses responses

4. **GradioUI Class:**
   - Creates web interface
   - Handles user input
   - Displays agent responses
   - Manages chat history

5. **PythonInterpreter:**
   - Sandboxed Python execution
   - Variable persistence
   - Import restrictions
   - Output capture

---

### **SmoLAgents vs. Other Frameworks:**

| Feature | SmoLAgents | LangChain | CrewAI |
|---------|------------|-----------|---------|
| **Main Idea** | Agent writes Python code to use tools | Chain of tool calls | Multi-agent collaboration |
| **Tool Usage** | `tool(arg1, arg2)` in Python | Function calling API | Task delegation |
| **Memory** | Python variables persist | Conversation buffer | Shared memory |
| **Flexibility** | High (can write any Python) | Medium | Medium |
| **Learning Curve** | Steep | Medium | Easy |

---

## **📊 SUMMARY DIAGRAM:**

```
┌─────────────────────────────────────────────────────────────┐
│                       YOU RUN app.py                        │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│  1. Load environment (.env)                                 │
│  2. Load tools (web_search, suggest_menu, etc.)            │
│  3. Load prompts (prompts.yaml)                            │
│  4. Create model (LiteLLMModel → DeepSeek)                 │
│  5. Create agent (CodeAgent with tools + prompts)          │
│  6. Launch UI (Gradio web interface)                       │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                   YOU TYPE A QUESTION                        │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│  agent.run(question)                                        │
│    ├─ Add question to memory                               │
│    └─ LOOP (max 10 steps):                                 │
│         ├─ Build prompt (system + memory)                  │
│         ├─ Call LLM API (DeepSeek)                         │
│         ├─ Parse response (extract code)                   │
│         ├─ Execute code (call tools)                       │
│         ├─ Capture output                                  │
│         ├─ Save variables to state                         │
│         ├─ Add to memory                                   │
│         └─ If final_answer() → break                       │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                   RETURN FINAL ANSWER                        │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                   DISPLAY IN CHAT UI                         │
└─────────────────────────────────────────────────────────────┘
```

---

## **🎯 KEY TAKEAWAYS:**

1. **Agent = Loop:** Keep calling LLM → Execute code → Check if done
2. **Memory = Context:** Each step sees all previous steps
3. **State = Variables:** Python variables persist between steps
4. **Tools = Functions:** Injected into code execution namespace
5. **No Persistence:** Memory cleared when app closes (unless you add logging)
6. **SmoLAgents handles:** Loop logic, code parsing, execution, tool injection, error handling
7. **You provide:** Tools, prompts, model configuration
8. **Result:** A fully functional AI agent that can reason and use tools!

---

## **📚 Additional Resources:**

- **SmoLAgents Documentation:** https://github.com/huggingface/smolagents
- **LiteLLM Documentation:** https://docs.litellm.ai/
- **Gradio Documentation:** https://gradio.app/docs/
- **OpenTelemetry:** https://opentelemetry.io/
- **Langfuse:** https://langfuse.com/

---

**Last Updated:** 2024
**Project:** Alfred Agent - Batman Butler Party Planner
