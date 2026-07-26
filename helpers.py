from langchain_core.messages import AIMessage, HumanMessage, ToolMessage

def build_chat_history(messages):
    """
    Convert Streamlit chat history into the format
    expected by LangChain agents.
    """

    history = []

    for msg in messages:

        history.append(
            {
                "role": msg["role"],
                "content": msg["content"]
            }
        )

    return history

def extract_tool_calls(messages):
    """
    Extract tool names from the returned LangChain messages.

    Returns:
        List[str]
    """

    tool_calls = []

    for message in messages:

        if hasattr(message, "tool_calls") and message.tool_calls:

            for call in message.tool_calls:

                tool_calls.append(call["name"])

    return tool_calls

def get_final_response(messages):
    """
    Return the last AI response.
    """

    for message in reversed(messages):

        if isinstance(message, AIMessage):

            return message.content

    return ""


def extract_weather(messages):
    """
    Extract weather tool output from ToolMessages.

    Returns:
        dict | None
    """

    for message in messages:

        if isinstance(message, ToolMessage):

            content = message.content

            if isinstance(content, dict):

                if "temperature" in content:

                    return content

    return None

def extract_news(messages):
    """
    Extract news tool output.

    Returns:
        list | None
    """

    for message in messages:

        if isinstance(message, ToolMessage):

            content = message.content

            if isinstance(content, list):

                return content

    return None

def get_tool_timeline(messages):
    """
    Create a simple execution timeline.

    Returns:
        list[str]
    """

    timeline = []

    for message in messages:

        if hasattr(message, "tool_calls") and message.tool_calls:

            for tool in message.tool_calls:

                name = tool["name"]

                if name == "get_weather":

                    timeline.append(
                        "🌤 Retrieving weather information..."
                    )

                elif name == "get_news":

                    timeline.append(
                        "📰 Searching latest news..."
                    )

        elif isinstance(message, ToolMessage):

            timeline.append(
                "✅ Tool executed successfully"
            )

    return timeline

def needs_weather(question):
    """
    Detect if the prompt asks for weather.
    """

    question = question.lower()

    keywords = [
        "weather",
        "temperature",
        "humidity",
        "forecast",
        "rain",
        "climate"
    ]

    return any(word in question for word in keywords)

def needs_news(question):
    """
    Detect if the prompt asks for news.
    """

    question = question.lower()

    keywords = [
        "news",
        "latest",
        "headline",
        "headlines",
        "updates"
    ]

    return any(word in question for word in keywords)

def format_weather(weather):
    """
    Convert weather dictionary into readable text.
    """

    if not weather:
        return ""

    if "error" in weather:
        return weather["error"]

    return (
        f"📍 {weather['city']}\n\n"
        f"🌡 Temperature: {weather['temperature']}°C\n"
        f"☁ Condition: {weather['description']}\n"
        f"💧 Humidity: {weather['humidity']}%\n"
        f"💨 Wind Speed: {weather['wind_speed']} m/s"
    )