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
            return self.chat_memory[field]
            
        elif field not in self.chat_memory:
            
     
            answer=input(f"what is your {field}:")
            self.chat_memory[field]=answer
            return answer
    def profile_summary(self):
        
        if "name"in self.chat_memory:
            print(f"your name is :{self.chat_memory["name"]}")
        if "age" in self.chat_memory:
            a_ge=int(self.chat_memory["age"])
            if a_ge<18:
                print("you are minor")
            elif a_ge>=18:
                print("you are adult")
            else:
                print("inavlid!")
        if "weight"in self.chat_memory and "height"in self.chat_memory:
            weight=float(self.chat_memory["weight"])
            height_cm=float(self.chat_memory["height"])
           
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
                
bot=chatbot()
for field in bot.field:
    bot.ask_question(field)
print(".......Profile Summary.....")
bot.profile_summary()
            

            
        
        