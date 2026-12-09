import json
from datetime import datetime
from pathlib import Path
from openai import OpenAI

client = OpenAI()

model_name = "gpt-6-luna"

question = input("Enter your question: ")

response = client.responses.create(
    model=model_name,
    input=question
)

answer = response.output_text

print("\nAI Answer:")
print(answer)

# Create a record of the conversation
conversation = {
    "timestamp": datetime.now().astimezone().isoformat(timespec="seconds"),
    "model": model_name,
    "question": question,
    "answer": answer
}

# Find the JSON file in the same folder as this Python program
file_path = Path(__file__).with_name("conversation_history.json")

# Load existing conversations, if the file exists
if file_path.exists():
    with open(file_path, "r", encoding="utf-8") as file:
        history = json.load(file)
else:
    history = []

# Add the new conversation to the history
history.append(conversation)

# Save the updated history to the JSON file
with open(file_path, "w", encoding="utf-8") as file:
    json.dump(history, file, indent=4, ensure_ascii=False)

print("\nConversation saved to conversation_history.json")
