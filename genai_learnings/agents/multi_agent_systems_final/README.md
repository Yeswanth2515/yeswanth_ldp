# Multi-Agent Systems — Single Chatbot UI

This version keeps the original six agent examples and adds a single Flask chatbot UI around them.

## What was preserved

The original agent architecture and prompts are preserved:

1. Sequential
   - Research Agent
   - Writer Agent
   - Reviewer Agent

2. Parallel
   - Sentiment Agent
   - Feature Agent
   - Complaint Agent
   - `ThreadPoolExecutor(max_workers=3)`

3. Supervisor / Orchestrator
   - Supervisor
   - Hotel Agent
   - Places Agent
   - Budget Agent
   - worker agents execute in parallel

4. Hierarchical
   - Main Supervisor
   - Sales Supervisor
   - Customer Supervisor
   - Sales / Revenue / Feedback / Support workers
   - nested parallel execution

5. Handoff
   - General Support Agent
   - Billing Agent
   - Technical Agent
   - General Response Agent
   - classification-based routing

6. Collaborative
   - Developer Agent
   - Code Reviewer
   - Security Agent
   - parallel review
   - Developer revision

The main change is that the old `input()` / `print()` execution sections were moved behind `if __name__ == "__main__":` and each file now exposes a `run_<architecture>()` function. This lets Flask call the exact same agent workflow from the UI.

## URL routing

One UI is used for all six architectures.

```text
http://127.0.0.1:5000/agent/sequential
http://127.0.0.1:5000/agent/parallel
http://127.0.0.1:5000/agent/supervisor
http://127.0.0.1:5000/agent/hierarchical
http://127.0.0.1:5000/agent/handoff
http://127.0.0.1:5000/agent/collaborative
```

The frontend sends the message to:

```text
POST /api/chat/<agent_type>
```

For example:

```text
POST /api/chat/parallel
```

runs `run_parallel()` from:

```text
agents/parallel_agent.py
```

## Project structure

```text
multi_agents_with_ui/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── agents/
│   ├── __init__.py
│   ├── common.py
│   ├── agent_runner.py
│   ├── sequential_agent.py
│   ├── parallel_agent.py
│   ├── supervisor_agent.py
│   ├── hierarchical_agent.py
│   ├── handoff_agent.py
│   └── collaborative_agent.py
│
├── templates/
│   ├── index.html
│   └── 404.html
│
└── static/
    ├── app.js
    └── style.css
```

## Setup

Use your existing Python 3.13 virtual environment.

```powershell
.\.venv313\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
pip install -r requirements.txt
```

Check Ollama:

```powershell
ollama list
```

The project expects:

```text
llama3.2:3b
```

Start the application:

```powershell
python app.py
```

Open:

```text
http://127.0.0.1:5000/
```

## How the routing works

```text
                    Browser
                       │
                       ▼
               One Chatbot UI
                       │
                 URL path
                       │
                       ▼
                Flask /agent/...
                       │
                       ▼
                 agent_runner.py
                       │
       ┌───────────────┼────────────────┐
       ▼               ▼                ▼
 sequential         parallel       supervisor
       │               │                │
       ├───────────────┼────────────────┤
       ▼               ▼                ▼
 hierarchical       handoff       collaborative
                       │
                       ▼
                 Ollama LLM
                 llama3.2:3b
```

## Example inputs

### Sequential

```text
Benefits of Artificial Intelligence in Education
```

### Parallel

```text
Product: Wireless Headphones

Customer Reviews:
Battery life is excellent and sound quality is amazing.
The headphones are comfortable but Bluetooth disconnects frequently.
Great noise cancellation, but the microphone quality is poor.
```

### Supervisor

```text
Plan a 3-day trip to Ooty.
Budget: INR 20000.
Preferences: nature, sightseeing, waterfalls and local food.
```

### Hierarchical

```text
Our e-commerce store sells smartphones and laptops.
Sales fell by 10% this month.
Revenue also decreased.
Customers are complaining about delayed deliveries and poor support.
Analyze the business and suggest improvements.
```

### Handoff

```text
I was charged twice for my subscription.
```

or:

```text
I cannot log in to the application.
```

### Collaborative

```text
Build a Python program that accepts student marks and calculates grades.
```

## Important learning point

The UI is not the multi-agent architecture itself.

The UI is only the common interface.

The architecture is implemented in the corresponding Python file.

For example:

```text
/agent/parallel
        │
        ▼
run_parallel()
        │
        ├── Sentiment Agent
        ├── Feature Agent
        └── Complaint Agent
```

This is why the same chatbot UI can represent all six architectures.

## Local/free setup

This project uses:

```text
Flask
LangChain
LangChain Ollama
Ollama
llama3.2:3b
```

No paid API key is required.

The travel example does not perform live hotel searches or bookings.
The research example does not browse the internet.
The handoff example uses classification-based Python routing rather than a native agent-to-agent handoff mechanism.


### Model
All agents use `gemini-3.5-flash-lite` through `agents/common.py`.
