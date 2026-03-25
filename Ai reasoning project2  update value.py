from datetime import datetime
print("answer the following questions")

class chatbot:
    def __init__(self):

        self.chat_memory={}
        
        self.field=["name","age","height","weight"]
        
    def ask_question(self,field):
     
        if field not in self.field:
            print("inavlid")
            return None
            
        if field in self.chat_memory:
            print(f"I already know your {field}: {self.chat_memory[field]['value']}")
            return self.chat_memory[field]
            
        elif field not in self.chat_memory:
            
     
            answer=input(f"what is your {field}:")
            timestamp=datetime.now()
            self.chat_memory[field]={
                "value":answer,
                "timestamp":timestamp
            }
            return answer
            
    def update_value(self):
        print("enter the field you want to update :")
        field=input()
        
        if field not in self.field:
            print("invalid!")
        
        elif field not in self.chat_memory:
            print("no such field exist")
            return None
        elif field in self.chat_memory:
            
            new_field=input("enter the value :  ")
            update_time=datetime.now()
            self.chat_memory[field]['value']=new_field
            self.chat_memory[field]['timestamp']=update_time
            
            
    def profile_summary(self):
        
        if "name"in self.chat_memory:
            print(f"your name is :{self.chat_memory["name"]["value"]}")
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
    def history(self):
        for field,value in self.chat_memory.items():
           print(f"{field}:{value["value"]} :{value["timestamp"]}")
                
bot=chatbot()
for field in bot.field:
    bot.ask_question(field)
print(".......Profile Summary.....")
bot.profile_summary()
bot.history()
bot.update_value()
bot.history()

            