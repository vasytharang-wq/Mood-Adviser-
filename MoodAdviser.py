name = input("Please kindly enter your name: ")
mood = input("How are you feeling today? happy/sad/tired/stressed/excited:")
energy = int(input("Enter Your energy level from 1 to 10: "))

if energy < 3:
    print("Alert: Your energy seems low today. Take some rest if needed.")

if energy >= 5:
    print("You have enough to do something productive today!")
else:
    print("Take it slow today and do something relaxing.")

if mood == "happy":
    advice = "Keep spreading your positive energy!"

elif mood == "sad":
    advice = "Talk to someone you trust or do something that makes youu feel better."
elif mood == "tired":
    advice = "Take some rest and after you wake up you will feel all better!"
elif mood == "stressed":
    advice = "Stop and speak with a trusted adult or you can talk with me if you want."
elif mood == "excited":
    advice = "Whats got you all worked up! Tell me what makes you so excited! I'm so happy for you!"
else:
    advice = "Every mood is okay. Take care of yourself today and everyday!"

import datetime 
today = datetime.datetime.now()

print("\n================================")
print("DAILY MOOD ADVISOR REPORT")
print("==================================")
print("Name:", name)
print("Energy level:", energy)
print("Date and Time:", today)
print("Advice:", advice)
print("==================================")

