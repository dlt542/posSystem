# MODULE 2.3 ACCOUNT LOG IN SCREEN

# Imports module(s)
import BackEnd
from BackEnd import * # Copies all the frames onto this file

# Creates Log In screen and the varibales (text / buttons) within it
emailLogin = StringVar()
passwordLogin = StringVar()

logInScreenText = Label(logInScreen, text="Log In", font=("Helvetica",BackEnd.fontSize,"bold"), fg=BackEnd.fontColour, 
                        bg=BackEnd.backgroundColour1) # The main text
emailLoginInputBox = Entry(logInScreen, textvariable=emailLogin,bg=BackEnd.backgroundColour2,
                            fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-5), borderwidth=3, relief='solid') # Email Input box
emailLoginLabel = Label(logInScreen, text="Email:", font=("Helvetica",BackEnd.fontSize-15), fg=BackEnd.fontColour,
                        bg=BackEnd.backgroundColour1) # The text to go next to the email input box
passwordLoginInputBox = Entry(logInScreen, textvariable=passwordLogin, show='*',bg=BackEnd.backgroundColour2,
                            fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-5), borderwidth=3, relief='solid') # Passowrd input box
passwordLoginLabel = Label(logInScreen, text="Password:", font=("Helvetica",BackEnd.fontSize-15), fg=BackEnd.fontColour,
                           bg=BackEnd.backgroundColour1) # The text to go next to the password input box

#-----------------------------------------------------------------------------------------------------

# Creates a function that checks if all the input boxes are filled
# Afterwards, the function checks if the email inputted by the user is in the accounts database or not
# If it is, the function will then check if the password inputted by the user is correct or not
def logInCheck():
    global emailLogin
    global passwordLogin
    elt = emailLogin.get()
    plt = passwordLogin.get()
    # Checks if the inputs from the user are valid (not empty) to log into an exisiting account
    if elt != "" and plt != "":
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        cursor.execute("SELECT userID FROM Accounts WHERE (email,password) = (?,?)",(elt,plt,))
        if cursor.fetchone(): # If there is an userID with the email AND password entered:
            cursor.execute("SELECT userID FROM Accounts WHERE (email,password) = (?,?)",(elt,plt,))
            BackEnd.currentUserID = cursor.fetchone()[0] # Sets the userID to the one of the current's account
            logInScreen.pack_forget() # Hides login screen
            softwareFunctionsMenu.pack(fill=BOTH, expand=True) # Loads the software functions main menu
            softwareFunctionsMenu.focus_set() # Sets focus on the software functions main menu
            BackEnd.currentScreen = softwareFunctionsMenu # Sets the 'Previous screen' variable to the software functions main menu
            conn.commit()
            conn.close()
        else:
            logInScreenText.configure(text="Invalid email or password")
            conn.commit()
            conn.close()
    else:
        logInScreenText.configure(text="Invalid. Please fill in all fields") # If not all inputs are given, this text will be displayed
logInEnterButton = Button(logInScreen, text="Enter", font=("Helvetica",BackEnd.fontSize-10), fg=BackEnd.fontColour,bg=BackEnd.backgroundColour2, 
                          command=logInCheck, borderwidth=3, relief='solid')

# Places the variables on the interface
logInScreenText.place(relx=0.5,rely=0.1,anchor='center')
emailLoginInputBox.place(relx=0.4,rely=0.3,anchor='w')
emailLoginLabel.place(relx=0.3,rely=0.3,anchor='center')
passwordLoginInputBox.place(relx=0.4,rely=0.4,anchor='w')
passwordLoginLabel.place(relx=0.3,rely=0.4,anchor='center')
logInEnterButton.place(relx=0.5,rely=0.7,anchor='center')

# Creates an exit button
logInExitButton = Button(logInScreen, text="↩ Back", font=("Helvetica",BackEnd.fontSize-10), 
                         fg=BackEnd.fontColour,bg=BackEnd.backgroundColour2, borderwidth=3, relief='solid')
logInExitButton.place(relx=0.05,rely=0.95,anchor="center") # Places the exit button


# Binds the function that checks login details to the enter key

def logInCheck2(event): # Creates a copy of the check login function with an event parameter to check whenever the user clicks enter
    global emailLogin
    global passwordLogin
    elt = emailLogin.get()
    plt = passwordLogin.get()
    # Checks if the inputs from the user are valid (not empty) to log into an exisiting account
    if elt != "" and plt != "":
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        cursor.execute("SELECT userID FROM Accounts WHERE (email,password) = (?,?)",(elt,plt,))
        if cursor.fetchone():
            cursor.execute("SELECT userID FROM Accounts WHERE (email,password) = (?,?)",(elt,plt,))
            BackEnd.currentUserID = cursor.fetchone()[0] # Sets the userID to the one of the current's account
            logInScreen.pack_forget() # Hides login screen
            softwareFunctionsMenu.pack(fill=BOTH, expand=True) # Loads the software functions main menu
            softwareFunctionsMenu.focus_set() # Sets focus on the software functions main menu
            BackEnd.currentScreen = softwareFunctionsMenu # Sets the 'Previous screen' variable to the software functions main menu
            conn.commit()
            conn.close()
        else:
            logInScreenText.configure(text="Invalid email or password")
            conn.commit()
            conn.close()
    else:
        logInScreenText.configure(text="Invalid. Please fill in all fields") # Updates the BackEnd.currentScreen value

emailLoginInputBox.bind('<Return>', logInCheck2) # Binds the check log in function to entry boxes
passwordLoginInputBox.bind('<Return>', logInCheck2)
logInScreen.bind('<Return>', logInCheck2) # Binds the check log in function to the login screen

# Creates a function that shows / hides the password typed into the entry box by the user
def logInShowHide():
    global show0
    if show0 == False: # Checks if the password is being shown (False means it is not not being shown)
        passwordLoginInputBox.configure(show='')
        logInShowHideButton.configure(text='Hide')
        show0 = True # Sets the show variable to true to show that the password is being shown
    else: # If the show1 variable isn't false, that means the password is being shown
        passwordLoginInputBox.configure(show='*',)
        logInShowHideButton.configure(text='Show')
        show0 = False # Sets the show variable to false to show that the password is being hidden

logInShowHideButton = Button(logInScreen, text='Show', command=logInShowHide,
                               bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,  font=('Helvetica', BackEnd.fontSize-12)
                               , borderwidth=3, relief='solid') # Creates a show / hide password button
show0 = False # A boolean variable to represent if the password is being shown or not

logInShowHideButton.place(relx=0.78, rely=0.4, anchor='w', relwidth=0.05) # Places the show / hide button