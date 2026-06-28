#building mini AI chatbot
#this is a rule based
#RULE BASED CHAT ASSISTANT USING PYTHON
# AI study Buddy rule based chat assistant
print("Welcome to rule based chatbot!")
print("u can ask me basic qns and type 'bye' to exit from the bot")
responses = {
    "hello": "hi! welcome. How can I help you",
    "How are You": "I am Fine, Thankyou",
    "who are you": "I am smart AI chatbot",
    "Motivate me": "Stay happy! Good things take time",
    "happy": "Great to hear that"
}
def getResponseBot(userQn):
    userQn = userQn.lower()
    for eachKey in responses:
        if eachKey in userQn:
            return responses[eachKey]
        
    return "SORRY!! I AM STILL LEARNING THAT"

while True:

    userInput = input("Please ask your qn:")
    if "bye" in userInput.lower():
        print("Bot Response : Goodbye! Have a nice day.")
        break
    reply = getResponseBot(userInput)
    print("Bot Response :", reply)

