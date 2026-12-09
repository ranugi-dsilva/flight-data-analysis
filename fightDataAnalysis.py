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

# Outcome 1 – Total flights
def updateAns1():
    outcomes[0] = len(CDG2024)
    
# Outcome 2 – Terminal two
def updateAns2():
    terminal_count = 0

    for flight in CDG2024:
        if flight[8] == "2":
            terminal_count += 1

    outcomes[1] = terminal_count
# Outcome 3 – Flights under 600 miles
    
def updateAns3():
    distance_count = 0
    
    for flight in CDG2024:
        if int(flight[5]) < 600:
            distance_count +=1
            
    outcomes[2] = distance_count

# Outcome 4 – Amsterdam departures
def updateAns4():
    amsterdam_count = 0
    
    for flight in CDG2024:
        if flight[4] == "AMS":
            amsterdam_count +=1    outcomes[3] = amsterdam_count

# Outcome 5 – Air France flights
def updateAns5():
    air_france_count = 0
    
    for flight in CDG2024:
        if flight[1][:2] == "AF":
            air_france_count +=1
    
    outcomes[4] = air_france_count

# Outcome 6 – British Airways percentage
def updateAns6():
    british_airways_count = 0
    
    for flight in CDG2024:
        if flight [1][:2] =="BA":
            british_airways_count +=1
            
    percentage = british_airways_count /len(CDG2024)* 100
    outcomes[5] = round(percentage, 1)
    
# Outcome 7 – Average BA or AF per hour
def updateAns7():
    combined_count = 0
    
    for flight in CDG2024:
        airline = flight[1][:2]
        
        if airline == "BA" or airline == "AF":
            combined_count += 1
    outcomes[6] = round(combined_count / 12, 2) # 12 is total number of hours , and 2 is decimal places
    
if login(): #Call the functions if login is successfull
    updateAns1()
    updateAns2()
    updateAns3()
    updateAns4()
    updateAns5()
    updateAns6()
    updateAns7()
    
# Display the calculated outcomes
    print()
    print("File selected - Planes departing "  "Charles De Gaulle International 2024")
    print()
    print(f"Total number of flights from CDG is {outcomes[0]}")
    print(f"Total number of flights from CDG terminal two is {outcomes[1]}")
    print(f"The total number of departures for flights under 600 miles was {outcomes[2]}")
    print(f"There are {outcomes[3]} departures flying to Amsterdam")
    print(f"There were {outcomes[4]} Air France flights from this airport")
    print(f"{outcomes[5]:.2f}% of the total flight departures were British Airways flights")
    print(f"There was an average of {outcomes[6]:.2f} BA or AF flights per hour from this airport")
