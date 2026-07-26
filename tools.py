import requests
from tavily import TavilyClient
from langchain.tools import tool
from config import OPENWEATHER_API_KEY, TAVILY_API_KEY

tavily_client = TavilyClient(
    api_key=TAVILY_API_KEY
)

@tool
def get_weather(city: str) -> dict:
    """
    Get the current weather for a city.
    """

    url = (
        "https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={OPENWEATHER_API_KEY}"
        "&units=metric"
    )

    try:

        response = requests.get(
            url,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return {

            "city": data["name"],

            "temperature": data["main"]["temp"],

            "feels_like": data["main"]["feels_like"],

            "condition": data["weather"][0]["main"],

            "description": data["weather"][0]["description"].title(),

            "humidity": data["main"]["humidity"],

            "pressure": data["main"]["pressure"],

            "wind_speed": data["wind"]["speed"]

        }

    except requests.exceptions.HTTPError:

        return {
            "error": "City not found."
        }

    except requests.exceptions.Timeout:

        return {
            "error": "Weather service timed out."
        }

    except Exception as e:

        return {
            "error": str(e)
        }

@tool
def get_news(city: str) -> list:
    """
    Get the latest news for a city.
    """

    try:

        response = tavily_client.search(

            query=f"Latest news in {city}",

            search_depth="advanced",

            max_results=5

        )

        articles = []

        for item in response.get("results", []):

            articles.append(

                {

                    "title": item.get(
                        "title",
                        "No Title"
                    ),

                    "summary": item.get(
                        "content",
                        "No Summary"
                    ),

                    "url": item.get(
                        "url",
                        ""
                    )

                }

            )

        return articles

    except Exception:

        return []
TOOLS = [

    get_weather,

    get_news

]