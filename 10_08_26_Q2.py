# Chatbot for frequently asked questions
print("FAQ Chatbot")
print("Type 'exit' to end the conversation")

while True:
    
    question = input("Enter your query: ")
    q = question.lower()

    if q == "hello" or q == "hi":
        print("Hello, How may I help you ?")

    elif "hours" in q or "working" in q :
        print("Our working hours are between 10 AM - 5 PM")

    elif "contact" in q or "connect" in q :
        print("You can contact us through mail: XYZcompany@gmail.com")

    elif "location" in q or "located" in q :
        print("We are located at Kolkata")

    elif q == "exit":
        print("Thank you for chatting with us!")
        break
    else:
        print("Sorry, I am not able to understand your question.")
