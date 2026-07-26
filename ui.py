import streamlit as st

def load_css():

    st.markdown("""
    <style>

    .main{
        background:#f6f8fb;
    }

    .block-container{
        max-width:1100px;
        padding-top:2rem;
    }

    .stChatMessage{
        border-radius:12px;
    }

    [data-testid="stMetric"]{
        background:#f9fafb;
        border:1px solid #E5E7EB;
        border-radius:12px;
        padding:12px;
    }

    footer{
        visibility:hidden;
    }

    </style>
    """, unsafe_allow_html=True)

def show_header():

    st.title("🏙️ City Intelligence Agent")

    st.caption(
        "Get live weather updates and latest city news using AI."
    )


def show_sidebar():

    with st.sidebar:

        st.header("About")

        st.write("""
This application uses:

- 🌤 OpenWeather API
- 📰 Tavily Search
- 🤖 Mistral AI
- 🔗 LangChain Agent
""")

        st.divider()

        st.subheader("Example Questions")

        st.markdown("""
- Weather in Hyderabad

- Latest news in Pune

- Weather and news in Delhi

- Compare Mumbai and Bangalore weather
""")

        st.divider()

        clear = st.button(
            "🗑 Clear Chat",
            use_container_width=True
        )

    return clear

def display_chat(messages):

    for message in messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])


def create_status():

    return st.status(
        "Processing your request...",
        expanded=True
    )

def display_weather(weather):

    if not weather:
        return

    if "error" in weather:

        st.error(weather["error"])
        return

    st.divider()

    st.subheader(f"🌤 Weather • {weather['city']}")

    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "🌡 Temperature",
            f"{weather['temperature']} °C"
        )

        st.metric(
            "💧 Humidity",
            f"{weather['humidity']} %"
        )

    with col2:

        st.metric(
            "💨 Wind Speed",
            f"{weather['wind_speed']} m/s"
        )

        st.metric(
            "☁ Condition",
            weather["description"]
        )

def display_news(news):

    if not news:
        return

    st.divider()

    st.subheader("📰 Latest News")

    for article in news:

        with st.container(border=True):

            st.markdown(
                f"### {article['title']}"
            )

            st.write(article["content"])

            if article["url"]:

                st.link_button(
                    "Read More ↗",
                    article["url"],
                    use_container_width=True
                )

def update_tool_status(status, tool_name):

    if tool_name == "get_weather":

        status.write(
            "🌤 Retrieving weather information..."
        )

    elif tool_name == "get_news":

        status.write(
            "📰 Searching latest news..."
        )

def show_footer():

    st.divider()

    st.caption(
        "Built with ❤️ using Streamlit • LangChain • "
        "Mistral AI • OpenWeather API • Tavily"
    )