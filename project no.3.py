class calculatortool:
 def execute(self,expression):
  try:
   result=eval(expression,{"__builtins__":None},{})
   return result
  except:
   return "Error: Invalid expression"
  
class Notestool:
   def __init__(self):
    self.notes=[]

   def add_notes(self,notes):
      self.notes.append(notes)
      return "notes saved "

   def view_notes(self):
     if not self.notes:
        print("No notes available")
     return "\n".join(self.notes)

class assistantbot:
  def __init__(self):
    self.calculator=calculatortool()
    self.notestool=Notestool()
    self.running=True

    self.command={
            "calc": self.use_calculator,
            "addnote": self.add_note,
            "viewnotes": self.view_notes,
            "exit": self.exit_bot
    }
  def use_calculator(self):
        expression=input("Enter expression to calculate: ")
        result=self.calculator.execute(expression)
        print(f"Result: {result}")          

  def add_note(self): 
      notes=input("Enter notes to save: ")
      print(self.notestool.add_notes(notes))

  def view_notes(self):
    
      print(self.notestool.view_notes())

  def exit_bot(self):
      print("Exiting assistant bot. Goodbye!")
      self.running =False

  def process_command(self,cmd):
      if cmd in self.command:
        self.command[cmd]()
      else:
        print("Unknown command.")
        
bot=assistantbot()
while bot.running:
  command=input("enter the command ")
  bot.process_command(command)

   
       

