from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

while True:
    user_input = input("You: ")

    if user_input.lower() == "bye":
        print("Chatbot: Bye! 👋")
        break

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": user_input}
        ]
    )

    print("Chatbot:", response.choices[0].message.content)
