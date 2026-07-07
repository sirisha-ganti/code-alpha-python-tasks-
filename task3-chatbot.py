# Basic Chatbot

while True:
    user = input("You: ").lower()

    if user == "hello":
        print("others: Hi!")
    elif user == "how are you":
        print("others: I'm fine, thanks!")
    elif user == "bye":
        print("others: Goodbye!")

    elif user == "what is your name":
        print("others: My name is BasicBot.")

    	

    elif user == "good morning":
        print("others: Good morning! Have a great day.")

    elif user == "good afternoon":
        print("others: Good afternoon!")

    elif user == "good evening":
        print("others: Good evening!")

    elif user == "what are you doing":
        print("others:nothing.")

    

    elif user == "what is python":
        print("others: Python is a popular programming language.")

    elif user == "what is ai":
        print("others: AI stands for Artificial Intelligence.")

    elif user == "thank you":
        print("others: You're welcome!")

    elif user == "thanks":
        print("otherst: Happy to help!")

    elif user == "what time is it":
        print("others: Sorry, I can't check the current time.")

    elif user == "what is your favorite color":
        print("others: I like blue.")

    elif user == "do you like music":
        print("others: Yes, music is fun!")

    elif user == "what is your hobby":
        print("others: Chatting with people.")

    

    elif user == "are you real":
        print("others: I'm a virtual chatbot.")

    elif user == "can you help me":
        print("others: Of course! I'll try my best.")

    elif user == "i am happy":
        print("others: That's great to hear!")

    elif user == "i am sad":
        print("others: I hope things get better soon.")

    elif user == "what can you do":
        print("others: I can answer simple questions.")


    elif user == "do you like games":
        print("others: Yes, games are fun to talk about.")
    elif user == "motivate me": 
        print("others: Every expert was once a beginner. Keep going!")
        

    elif user == "bye":
        print("others: Goodbye!")
        break

    else:
        print("others: Sorry, I don't understand.")
