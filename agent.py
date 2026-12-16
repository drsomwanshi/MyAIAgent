import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Import your custom functions from tools.py
from tools import get_current_datetime, save_note

# 1. Load environment variables from .env
load_dotenv()

if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY not found. Please check your .env file.")

# 2. Initialize the Gemini client
client = genai.Client()

# 3. Configure the agent's instructions and available tools
agent_config = types.GenerateContentConfig(
    system_instruction=(
        "You are a helpful personal assistant agent. "
        "Use your available tools whenever the user asks for the time or "
        "wants to save a note. Always confirm once a tool action is complete."
    ),
    tools=[get_current_datetime, save_note],
    temperature=0.2,
)

# 4. Create a chat session so the agent remembers conversation context
#chat = client.chats.create(model="gemini-2.5-flash", config=agent_config)
# Change this line:
# chat = client.chats.create(model="gemini-2.5-flash", config=agent_config)

# To this:
chat = client.chats.create(model="gemini-3.5-flash-lite", config=agent_config)


def run_agent():
    print("🤖 Agent initialized! Type 'exit' to quit.\n")
    while True:
        user_input = input("You: ")
        if user_input.strip().lower() in ["exit", "quit"]:
            print("Agent: Goodbye!")
            break

        if not user_input.strip():
            continue

        try:
            # The SDK automatically executes tool calls and returns the final text
            response = chat.send_message(user_input)
            print(f"\nAgent: {response.text}\n")
        except Exception as e:
            print(f"\n[Error]: {e}\n")


if __name__ == "__main__":
    run_agent()
