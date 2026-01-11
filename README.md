# 🤖 Atomberg Agentic AI + IoT Demo

A production-grade **Agentic AI system** that controls Atomberg IoT devices (smart fans) using **natural language commands**.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-Latest-green.svg)
![LangGraph](https://img.shields.io/badge/LangGraph-Latest-orange.svg)

---

## 🎯 What This Project Does

Type natural language like:
> *"Turn on the bedroom fan at speed 3"*

And the AI agent will:
1. **Understand** your intent
2. **Extract** device ID, power state, speed
3. **Execute** the command via IoT API

---

## 🏗️ Architecture

```
💬 User Input: "Turn on bedroom fan at speed 3"
        │
        ▼
┌─────────────────────────────────────────────────┐
│              🧠 AI AGENT (LangGraph)            │
├─────────────────────────────────────────────────┤
│  ┌─────────┐    ┌─────────┐    ┌─────────────┐  │
│  │ Planner │ →  │ Router  │ →  │Tool Executor│  │
│  │(GPT-4o) │    │         │    │             │  │
│  └─────────┘    └─────────┘    └─────────────┘  │
└─────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────┐
│           🔧 LangChain Tool                     │
│      control_atomberg_device()                  │
└─────────────────────────────────────────────────┘
        │
        ▼
┌─────────────────────────────────────────────────┐
│           🌐 Atomberg IoT API                   │
│      (Real API or Mock Server)                  │
└─────────────────────────────────────────────────┘
        │
        ▼
    ✅ Fan turns ON at speed 3!
```

---

## 📁 Project Structure

```
Atomberg_Agentic_AI_IoT_Demo/
├── agent.py              # LangGraph AI Agent
├── tools.py              # LangChain Tool Definition
├── atomberg_tool.py      # Atomberg API Controller
├── token_manager.py      # OAuth Token Management
├── run_demo.py           # Main demo (real API)
├── run_mock_demo.py      # Demo with mock server
├── mock_server.py        # Flask mock API server
├── requirements.txt      # Dependencies
├── README.md             # This file
└── POSTMAN_TESTING.md    # Postman testing guide
```

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| **LangGraph** | AI Agent workflow orchestration |
| **LangChain** | Tool integration framework |
| **OpenAI GPT-4o-mini** | Natural language understanding |
| **Flask** | Mock API server |
| **Python** | Core language |

---

## 🚀 Quick Start

### 1. Clone & Setup

```bash
git clone https://github.com/asbhosekar/Agentic-AI-IOT.git
cd Agentic-AI-IOT

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate
# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Set OpenAI API Key

```bash
# Windows
set OPENAI_API_KEY=your-api-key-here

# Mac/Linux
export OPENAI_API_KEY=your-api-key-here
```

### 3. Run with Mock Server (Recommended for Testing)

```bash
python run_mock_demo.py
```

### 4. Try Commands

```
> Turn on the bedroom fan at speed 3
> Switch off fan001
> Set living room fan speed to 5
```

---

## 🧪 Testing with Postman

See [POSTMAN_TESTING.md](POSTMAN_TESTING.md) for detailed instructions.

**Quick Start:**
```bash
# Start mock server
python mock_server.py
```

Then test endpoints at `http://localhost:5000`

---

## 📱 Available Mock Devices

| Device ID | Name |
|-----------|------|
| `3c84275783dc` | Living Room Fan |
| `fan001` | Bedroom Fan |
| `fan002` | Kitchen Fan |

---

## 🔌 Supported API Payloads

```json
// Turn ON with speed
{"device_id": "fan001", "command": {"power": true, "speed": 3}}

// Turn OFF
{"device_id": "fan001", "command": {"power": false}}

// Change speed only
{"device_id": "fan001", "command": {"speed": 5}}
```

---

## 🎓 Key Learnings

1. **Agentic AI Architecture** - Planner → Router → Executor pattern
2. **LangGraph StateGraph** - Managing conversation state
3. **Tool Binding** - How LLMs decide to use external tools
4. **API Mocking** - Testing without real hardware
5. **Token Management** - OAuth refresh patterns

---

## 🔮 Future Enhancements

- [ ] Voice control integration
- [ ] Multi-device commands
- [ ] Scheduling & automation
- [ ] Energy usage analytics
- [ ] Support for more IoT devices

---

## 📄 License

MIT License - Feel free to use and modify!

---

## 🤝 Connect

Built with ❤️ during a weekend learning session.

**#AgenticAI #IoT #LangChain #LangGraph #Python**