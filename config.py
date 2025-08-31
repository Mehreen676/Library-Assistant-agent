from agents import OpenAIChatCompletionsModel, AsyncOpenAI
from decouple import config


key=config("GEMINI_API_KEY")
base_url=config("BASE_URL")

gemini_client= AsyncOpenAI(
    api_key=key,
    base_url=base_url,
)
MODEL=OpenAIChatCompletionsModel(
    openai_client=gemini_client,
    model="gemini-2.5-flash"
)
