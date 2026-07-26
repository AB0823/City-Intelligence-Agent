import streamlit as st

from agent import get_agent

from ui import (
    load_css,
    show_header,
    show_sidebar,
    show_footer,
    display_chat,
    create_status,
    display_weather,
    display_news,
    update_tool_status,
)

from helpers import (
    build_chat_history,
    extract_weather,
    extract_news,
    extract_tool_calls,
    get_final_response,
)
st.set_page_config(
    page_title="City Intelligence Agent",
    page_icon="🏙️",
    layout="wide",
)

load_css()
agent = get_agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

show_header()

clear_chat = show_sidebar()

if clear_chat:
    st.session_state.messages = []
    st.rerun()

display_chat(
    st.session_state.messages
)
prompt = st.chat_input(
    "Ask about weather or city news..."
)

if prompt:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt,
        }
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        status = create_status()

        status.write(
            "🧠 Understanding your question..."
        )

        history = build_chat_history(
            st.session_state.messages
        )
        try:

            result = agent.invoke(
                {
                    "messages": history
                }
            )

            messages = result["messages"]

            tool_calls = extract_tool_calls(messages)

            if tool_calls:

                for tool in tool_calls:

                    update_tool_status(
                        status,
                        tool
                    )

            else:

                status.write(
                    "💬 No tools required."
                )

            status.write(
                "🤖 Generating response..."
            )

            weather_data = extract_weather(
                messages
            )

            news_data = extract_news(
                messages
            )

            answer = get_final_response(
                messages
            )

            status.update(
                label="Completed",
                state="complete"
            )

        except Exception as e:

            status.update(
                label="Request Failed",
                state="error"
            )

            st.error(
                "Unable to process your request."
            )

            with st.expander(
                "Show Error"
            ):
                st.code(str(e))

            answer = (
                "Sorry, something went wrong."
            )

            weather_data = None
            news_data = None

        st.markdown(answer)

        if weather_data:

            display_weather(
                weather_data
            )

        if news_data:

            display_news(
                news_data
            )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer,
            }
        )

show_footer()