from datetime import datetime
print("answer the following questions")
chat_memory={}
fields=["name","age","height","weight"]
for field in fields:
  answer=input(f"what is your {field}?")
  timestamp=datetime.now()
  chat_memory[timestamp]={
   "field":field,
   "value":answer
  }

for timestamp,value in chat_memory.items():
     print(f"at {timestamp}, the {value['field']} was {value['value']}")

for timestamp,value in chat_memory.items():
    if value["field"]=="age":
      age=int(value["value"])
      if age<18:
             print("So it means you are a minor")
      else:
            print(" So it means you are an adult")





 
      