import json
from datetime import datetime
import os 

class chatbot:
    def __init__(self):
        self.chat_memory={}
        self.field=["name","age","height","weight"]
        self.load_memory()

    def load_memory(self):
        if os.path.exists("py.json"):
            with open ("py.json","r")as file :
                self.chat_memory=json.load(file)
                print("Memory loaded successfully.")    
        else:
            print("No existing memory found. Starting fresh.")
            self.chat_memory={}
    
    def save_memory(self):
        with open ("py.json","w")as file:
            json.dump(self.chat_memory,file,indent=4)
            print("Memory saved successfully.")

    def view_memory(self):
        print("....Saved information.....")
        for field, data in self.chat_memory.items():
            print(f"{field}: {data['value']} (updated{data['timestamp']})")
    
    
    def ask_question(self,field):
        if field not in self.field:
            print("Invalid field. Please choose either 'name' or 'age' or others in the list.")
            return None
        if field in self.chat_memory:
            print(f"Your {field} is : {self.chat_memory[field]['value']}")
            return self.chat_memory[field]['value']
        elif field not in self.chat_memory:

            ans=input(f"enter the {field}:")
            timestamp=datetime.now().isoformat()
            self.chat_memory[field]={
                "value":ans,
                "timestamp":timestamp
            }
            self.save_memory()
            return ans
    def update_value(self):
        field=input("Enter the field you want to update : ")
        if field not in self.field:
            print("Invalid field. Please choose either 'name' or 'age' or others in the list.")
        elif field not in self.chat_memory:
            print(f"{field} is not in memory. Please add it first.")
        elif field in self.chat_memory:
           
            new_value=input(f"Enter the new value for {field}: ")       
            timestamp=datetime.now().isoformat()
            self.chat_memory[field]['value']=new_value
            self.chat_memory[field]['timestamp']=timestamp
            self.save_memory()
           
    
    def show_health_summary(self):
        try:
            weight = float(self.chat_memory["weight"]["value"])
            height = float(self.chat_memory["height"]["value"]) / 100

            bmi = weight / (height ** 2)
            print("....Health Summary.....")
            print(f"Your BMI is: {bmi:.2f}")

            if bmi < 18.5:
                print("You are underweight.")
            elif bmi < 25:
                print("You are normal weight.")
            else:
                print("You are overweight.")
        except:
            print("Height or weight data missing.")

    def main_summary(self):
             while True:
              print("\n===== MAIN MENU =====")
              print("1. View saved information")
              print("2. Update a field")
              print("3. Show health summary")
              print("4. Exit")

              choice = input("Enter your choice: ")
              if choice=="1":
                self.view_memory()
              elif choice=="2":
                self.update_value()
              elif choice=="3":
                self.show_health_summary()
              elif choice=="4":
                print("Exiting the program. Goodbye!")
                break   
              else:
                print("Invalid choice. Please try again.")

        
bot=chatbot()
bot.main_summary()
print("Program ended.Thank you for using me .")

