# Rule based AI Python ChatBot

import datetime
import time

name=input("sawgat hai, enter your name : ")

presentHour = datetime.datetime.now().hour

if 5 <= presentHour <=11:
    print("good morning", name)
elif 12 <= presentHour <=17:
    print("good afternoon", name)
elif 17<= presentHour <=20:
    print("good evening", name)
else:
    print("good night", name)        

print("Namaste! Welcome to your buddy chatbot")
print("You can ask me basic question, Type 'bye' to exit from the bot")

#chatbot Memory Creation [dictionary of response]

response = {
    "hello": "hi, welcome. how can i help you?",
    "how are you": "Iam very fine. Thankyou",
    "who are you": "I am smart AI chatbot",
    "motivate me": " Keep going. Every bug of your project make you a better developer",
    "happy" : "Great to hear that ",
    "function kya hote hai": "jakar chapter 7 padho"
}

# Method/function of get response of chatbot
def getresponsebot(userQuestion): 
    userQuestion= userQuestion.lower()
    for eachkey in response:
        if eachkey in userQuestion:
            return response[eachkey]
        
    return "I am able to answer it I am in learning face"    

#Take user input

while True:

    userInput= input("Please ask your question : ")
    reply= getresponsebot(userInput)
    print("Bot Response : ", reply)

    if "bye" in userInput.lower():
        break