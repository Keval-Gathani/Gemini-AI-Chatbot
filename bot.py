from google import genai

client = genai.Client(api_key="YOUR_GEMINI_API_KEY")

chat = client.chats.create(model="gemini-3.5-flash")

print("AI Chatbot is running! Type 'exit' to quit.\n")
while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        print("Goodbye!")
        break
        
   
    response = chat.send_message(user_input)
    print(f"Bot: {response.text}\n")