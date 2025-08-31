from decouple import config
from agents import (
    Agent,
    Runner,
    input_guardrail,
    output_guardrail,
)
from agents import AsyncOpenAI, OpenAIChatCompletionsModel

# ✅ Gemini API Config
key = config("GEMINI_API_KEY")
base_url = config("BASE_URL")

gemini_client = AsyncOpenAI(
    api_key=key,
    base_url=base_url,
)

MODEL = OpenAIChatCompletionsModel(
    openai_client=gemini_client,
    model="gemini-2.5-flash"
)

# ✅ Input Guardrail
@input_guardrail
def library_input_guardrail(context, agent, user_input: str):
    non_library_keywords = ["weather", "joke", "sports", "news"]

    if any(word in user_input.lower() for word in non_library_keywords):
        return {
            "output": "⚠️ I can only answer library-related questions.",
            "tripwire_triggered": True
        }

    return {
        "output": user_input,
        "tripwire_triggered": False
    }

# ✅ Output Guardrail
@output_guardrail
def library_output_guardrail(context, agent, model_output: str):
    restricted_keywords = ["weather", "sports", "politics", "jokes"]

    if any(word in model_output.lower() for word in restricted_keywords):
        return {
            "output": "⚠️ I am restricted to library-related responses only.",
            "tripwire_triggered": True
        }

    return {
        "output": model_output,
        "tripwire_triggered": False
    }

# ✅ Agent
library_agent = Agent(
    name="Library Agent",
    model=MODEL,
    instructions="You are a helpful library assistant. Answer only questions related to books, authors, or library services."
)

# ✅ Runner
if __name__ == "__main__":
    response = Runner.run_sync(
        library_agent,
        "Can you suggest a book about Python programming?"
    )
    print("Final Output:", response.final_output)
