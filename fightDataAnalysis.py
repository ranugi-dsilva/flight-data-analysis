import math
from dataFile import CDG2024 #imports the list "CDG2024" from dataFile
outcomes=["outcome 1","outcome 2","outcome 3" ,"outcome 4","outcome 5","outcome 6","outcome 7"]

#username validation
valid_usernames = ("Ali","James" , "Bolotov", "Deepika", "Majeed") #variable initialization
def login():   #create a function
    for attempt in range(3):    # create a range for three attempts
        username = input("Please enter your login name:")   #get the input from user
        
        if username in valid_usernames :   #check whether if the username valid
            print("Hello", username,"! Login is valid.Data is now being processed ") 
            return True     #login successful

        print("Sorry, this is an invalid name")#display an error
       
    print("Login Attempts limit exceeded")#handle three failed attempts
    return False # login failed after all three attempts
    
login() #call the function

# Outcome 1 – Total flights
def updateAns1():
    outcomes[0] = len(CDG2024)
updateAns1() #call the updateAns1

# Outcome 2 – Terminal two
def updateAns2():
    terminal_count = 0

    for flight in CDG2024:
        if flight[8] == "2":
            terminal_count += 1

    outcomes[1] = terminal_count
updateAns2()    
