def title():
    print("========== SECRET AGENT DATABASE ===========")
title()

num=int(input("How many agents? :"))

agents=[]    
for i in range(num):
    agent={}
    name=input("Agent Name:")
    age=int(input("Agent Age:"))
    code=int(input("Agent Code:"))
    agent["name"]=name
    agent["age"]=age
    agent['code']=code

    agents.append(agent)

    
print(agents)    


for agent in agents:
    print(agent["name"],"->",agent["code"])
even=0
odd=0

for agent in agents:
    if agent["code"]%2==0:
        even+=1
    else:
        odd+=1
print("Even codes:",even)
print("Odd codes:",odd)
teenagers=0
adult=0
for agent in agents:
    if agent["age"]>=13 and agent["age"]<=19:
        teenagers+=1
    elif agent["age"]>19:
        adult+=1
print("Teenagers:",teenagers)
print("Adults:",adult)

longest=agents[0]["name"]

for agent in agents:
    if len(agent["name"])>len(longest):
        longest=agent["name"]
print("Longest Agent Name:",longest)

highest=agents[0]["code"]

for agent in agents:
    if agent["code"]>highest:
        highest=agent["code"]
print("Highest agent code:",highest)

sea=input("Enter agent name:")
found=False
for agent in agents:
    if sea==agent["name"]:
        found=True
if found:
    print("Agent Found")
    print("Age:",agent["age"])
    print("Code:",agent["code"])
else:
    print("Agent Not Found")
for agent in agents:
    if sea==agent["name"]:
        print(agent["name"],"->",agent["name"][0],len(agent["name"]),agent["name"][-1],agent["code"])
        
    
     
