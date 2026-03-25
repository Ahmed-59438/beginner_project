
import json

from datetime import datetime

class chatbot:
    def __init__(self):
        self.chat_memory={}
        self.field=["name","age","height","weight"]
        self.load_memory()

    def load_memory(self):
        try:
            with open("py.json","r") as file:
                self.chat_memory=json.load(file)
                print("Memory loaded successfully.")
        except FileNotFoundError:
                print("No existing memory found. Starting fresh.")
                self.chat_memory={}

    def save_memory(self):
         with open("py.json","w") as file:
              json.dump(self.chat_memory,file,indent=8)
              print("Memory save successfully .")

    def ask_question(self,field):
     
        if field not in self.field:
            print("inavlid")
            return None
            
        if field in self.chat_memory:
            print(f"I already know your {field}: {self.chat_memory[field]['value']}")
            return self.chat_memory[field]['value']
            
        elif field not in self.chat_memory:
            
     
            answer=input(f"what is your {field}:")
            timestamp=datetime.now().isoformat()
            self.chat_memory[field]={
                "value":answer,
                "timestamp":timestamp
            }
            self.save_memory()
            return answer          
    
    def update_value(self):
         
        field=input("Enter the field you want to update : ")
        if field not in self.field:
            print("Invalid field. Please choose either 'name' or 'age'or others in the list.")
        if field not in self.chat_memory:
            print(f"{field} is not in memory. Please add it first.")
        elif field in self.chat_memory:
            new_value=input(f"Enter the new value for {field}: ")       
            timestamp=datetime.now().isoformat()
            self.chat_memory[field]['value']=new_value
            self.chat_memory[field]['timestamp']=timestamp
           
            self.save_memory()
            print("Value updated successfully.")
           

    def profile_summary(self):
        
        if "name"in self.chat_memory:
            print(f"your name is :{self.chat_memory['name']['value']}")
        if "age" in self.chat_memory:
            a_ge=int(self.chat_memory["age"]["value"])
            if a_ge<18:
                print("you are minor")
            elif a_ge>=18:
                print("you are adult")
            else:
                print("inavlid!")
        if "weight"in self.chat_memory and "height"in self.chat_memory:
            weight=float(self.chat_memory["weight"]["value"])
            height_cm=float(self.chat_memory["height"]["value"])
           
            height_m=height_cm/100
           
            BMI=weight/(height_m**2)
            print(f"your BMI value is :{BMI:.2f}")
           
            if BMI<18.5:
                print("underweight")
            elif BMI<25:
                print("normal")
            elif BMI<30:
                print("overwight")
            else:
                print("obese")

    def show_history(self):
        for field,data in self.chat_memory.items():
            print(f"{field} was updated on {data['timestamp']} with value: {data['value']}")           

bot = chatbot()

for field in bot.field:
    bot.ask_question(field)

bot.profile_summary()
bot.show_history()

update = input("\nDo you want to update any field? (yes/no): ")
if update.lower() == "yes":
    bot.update_value()
    bot.profile_summary()
    bot.show_history()