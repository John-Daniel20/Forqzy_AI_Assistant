from config import OLLAMA_MODEL
import ollama
from modules.conversation import add_message, get_history

MODEL = "llama3.2:3b"

def ask_ai(prompt):

    add_message("user", prompt)

    response = ollama.chat(
    model=OLLAMA_MODEL,
    messages=get_history()
)

    reply = response["message"]["content"]

    add_message("assistant", reply)

    return reply