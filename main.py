# Contact Book - stores and searches contacts by name and phone number

def add_num(contacts):
  
   name_input = input("Enter a name: ")
   
   try: 
      num_input = int(input("Enter a number: ")) 
      if len(str(num_input)) < 10:
        print("Enter a 10 digit number.")
      elif len(str(num_input)) == 10:
         contacts[name_input] = num_input 
         print(contacts)
      elif len(str(num_input)) > 10:
        print("This number is to long")
      else:
        print("contact added")
   except ValueError:
      print("Enter a number not a letter")  
   






def search_contacts(contacts):
      search_input = input("Enter name: ")

      
      if search_input in contacts:
            print(contacts[search_input])
      else:
            print("Contact does not exist")









   









def main():
 contacts = {}
 
 while True:
   try: 
    menu_input = int(input("1. Add a contact 2. Search a contact 3. Quit\n"))
    if menu_input == 1:
     result = add_num(contacts)
    elif menu_input == 2:
       search_contacts(contacts)
    elif menu_input == 3:
       print("Goodbye.")
       break
    else:
       print("Please enter a number 1-3")
   except ValueError:
        print("Enter a number 1-3.")
    
   

    
    
    



main()
