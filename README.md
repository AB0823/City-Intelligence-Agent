# 🏙️ City Intelligence Agent

An AI-powered assistant built with **LangChain**, **Mistral AI**, and **Streamlit** that provides real-time **weather updates** and **latest city news** through intelligent tool calling.

The application leverages LangChain's `create_agent()` framework to dynamically invoke external tools based on user queries, providing an interactive conversational experience.

---

## 🚀 Features

- 🌦️ Real-time weather information using the OpenWeather API
- 📰 Latest city news powered by Tavily Search
- 🤖 AI-powered conversational interface using Mistral AI
- 🔧 Automatic tool selection with LangChain Agents
- 💬 Interactive chat interface built with Streamlit
- 📊 Tool execution timeline
- 🎨 Clean and responsive UI
- ⚡ Modular and scalable project architecture

---

## 🛠️ Tech Stack

| Category | Technology |
|----------|------------|
| Language | Python |
| LLM | Mistral AI |
| Framework | LangChain |
| UI | Streamlit |
| Weather API | OpenWeatherMap |
| Search API | Tavily |
| Environment | python-dotenv |

---

## 📂 Project Structure

```text
city-intelligence-agent/
│
├── main.py
├── agent.py
├── tools.py
├── helpers.py
├── ui.py
├── config.py
│
├── requirements.txt
├── .gitignore
├── README.md
│
└── assets/
    └── style.css
```

---

## 💬 Example Queries

Try asking:

- What's the weather in Hyderabad?
- Latest news in Bengaluru
- Weather and news for Mumbai
- Is it raining in Delhi?
- Give me today's news from Chennai

---

## 🧠 How It Works

1. User enters a city-related question.
2. LangChain Agent analyzes the request.
3. The appropriate tool(s) are selected automatically.
4. External APIs retrieve weather and/or news.
5. Mistral AI generates a natural language response.
6. Streamlit displays the response along with structured weather and news information.

---

## 🔌 APIs Used

### OpenWeather API

Provides:

- Current temperature
- Weather condition
- Humidity
- Wind speed
- Atmospheric pressure

### Tavily Search API

Provides:

- Latest city news
- Article summaries
- Source links

---

## 📸 Application Workflow

```text
User Query
     │
     ▼
LangChain Agent
     │
     ▼
Tool Selection
     │
 ┌──────────────┐
 │ Weather Tool │
 └──────────────┘
        │
        ▼
OpenWeather API

 ┌───────────┐
 │ News Tool │
 └───────────┘
        │
        ▼
 Tavily Search

        │
        ▼
 Mistral AI Response
        │
        ▼
 Streamlit Interface
```

---

## 🎯 Future Improvements

- Multi-city comparison
- 5-day weather forecast
- Interactive maps
- News categorization
- Voice interaction
- Conversation memory
- Additional city information (restaurants, attractions, hotels)
- Deployment on Streamlit Community Cloud

---

## 📚 Key Concepts Demonstrated

- LangChain Agents
- Tool Calling
- API Integration
- Prompt Engineering
- Streamlit UI Development
- Modular Python Architecture
- Environment Variable Management
- Error Handling
- REST API Integration

---

## 👩‍💻 Author

**Aditi B**

If you found this project useful, consider giving it a ⭐ on GitHub.
