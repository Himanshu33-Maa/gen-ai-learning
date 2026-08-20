import ollama

question = input("You: ")

response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": question
        }
    ]
)

print("AI:", response["message"]["content"])