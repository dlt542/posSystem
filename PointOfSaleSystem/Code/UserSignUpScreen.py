# MODULE 2.3 USER SIGN UP SCREEN

# Imports module(s)
import BackEnd
from BackEnd import * # Copies all the frames onto this file

# Creates Sign Up screen and the variables (text / buttons) within it
userEmail = StringVar()
userFirstName = StringVar()
userSurname = StringVar()
userPassword = StringVar()
userPasswordConfirmation = StringVar()

signUpScreenText = Label(signUpScreen, text="Sign Up", font=("Helvetica",fontSize,"bold"), fg=BackEnd.fontColour, bg=BackEnd.backgroundColour1)
emailInputBox = Entry(signUpScreen, textvariable=userEmail,bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                      font=('Helvetica',fontSize-5), borderwidth=3, relief='solid')
emailLabel = Label(signUpScreen, text="Email:", font=("Helvetica",fontSize-15), fg=BackEnd.fontColour,bg=BackEnd.backgroundColour1)
userFirstNameInputBox = Entry(signUpScreen, textvariable=userFirstName,bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                      font=('Helvetica',fontSize-5), borderwidth=3, relief='solid')
userFirstNameLabel = Label(signUpScreen, text="First Name:",font=("Helvetica",fontSize-15), fg=BackEnd.fontColour,bg=BackEnd.backgroundColour1)
userSurnameInputBox = Entry(signUpScreen, textvariable=userSurname,bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                      font=('Helvetica',fontSize-5), borderwidth=3, relief='solid')
userSurnameLabel = Label(signUpScreen, text="Surname:", font=("Helvetica",fontSize-15), fg=BackEnd.fontColour,bg=BackEnd.backgroundColour1)
userPasswordInputBox = Entry(signUpScreen, textvariable=userPassword, show='*',bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                      font=('Helvetica',fontSize-5), borderwidth=3, relief='solid')
userPasswordLabel = Label(signUpScreen, text="Password:", font=("Helvetica",fontSize-15), fg=BackEnd.fontColour,bg=BackEnd.backgroundColour1)
userPasswordConfirmationInputBox = Entry(signUpScreen, textvariable=userPasswordConfirmation, show='*',bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                         font=('Helvetica',fontSize-5), borderwidth=3, relief='solid')
userPasswordConfirmationLabel = Label(signUpScreen, text="Confirm Password:", font=("Helvetica",fontSize-15), 
                                      fg=BackEnd.fontColour,bg=BackEnd.backgroundColour1)

# Creates a function that checks if all the input boxes are filled, and the password and password confirmation 
# both match. Then, if all inputs are valid, a new user account is created with the given inputs and added to
# a database
def signUpCheck():
    global userEmail
    global userFirstName
    global userSurname
    global userPassword
    global userPasswordConfirmation
    uet = userEmail.get()
    ufnt = userFirstName.get()
    ust = userSurname.get()
    upt = userPassword.get()
    upct = userPasswordConfirmation.get()
    # Checks if the inputs from the user are valid (not empty) to create an acccount
    if uet !="" and ufnt !="" and ust !="" and upt !="" and upct !="":
      if upt == upct:
            # If inputs are valid, and both password and password confirmation match, then 
            # insert new account into database
            conn = sqlite3.connect('NEAaccountDatabase.db')
            cursor = conn.cursor()
            # Checks if there is another account already with the email inputted by the user
            cursor.execute("SELECT email FROM Accounts WHERE email = (?)",(uet,))
            if cursor.fetchone():
                signUpScreenText.configure(text="Account with this email already exists\nGo to login")
            else:
                # Inserts user's account details into accounts database so their account can be saved
             cursor.execute('INSERT INTO Accounts (email, firstname, surname, password) VALUES (?,?,?,?)',(uet,ufnt,ust,upt)) 
                # If new account is successfully made, automatically let user access the software:
             signUpScreen.pack_forget() # Hides sign up screen
             softwareFunctionsMenu.pack(fill=BOTH, expand=True) # Loads the software functions main menu
             softwareFunctionsMenu.focus_set() # Sets focus on the software functions main menu
             BackEnd.currentScreen = softwareFunctionsMenu # Sets the 'Previous screen' variable to the software functions main menu
                # If new account is successfully made, automatically set the settings as the default settings
             cursor.execute('''SELECT userID FROM Accounts ORDER BY userID DESC LIMIT 1;''') # Finds the userID of the most recently made account
             BackEnd.currentUserID = cursor.fetchone()[0] # Sets the userID as the currentUserID
             cursor.execute('''INSERT INTO Settings (fontColour, fontSize, screenMagnification, backgroundColour1, backgroundColour2, userID) 
                            VALUES ('Black', 30, NULL, '#868683', '#dcc894', (?))''', (BackEnd.currentUserID,))
             conn.commit()
             conn.close()
      else:
            signUpScreenText.configure(text="Password and Password Confirmation\ndo not match")
    else: 
        # Tells the user if the inputs are empty (therefore invalid)
        signUpScreenText.configure(text="Invalid. Please fill in all fields")
signUpEnterButton = Button(signUpScreen, text = "Enter", font=("Helvetica", BackEnd.fontSize-10), fg=BackEnd.fontColour,bg=BackEnd.backgroundColour2, 
                           command=signUpCheck, borderwidth=3, relief='solid')

# Places the variables on the interface
signUpScreenText.place(relx=0.5,rely=0.1,anchor='center')
emailInputBox.place(relx=0.4,rely=0.2,anchor='w')
emailLabel.place(relx=0.25,rely=0.2,anchor='center')
userFirstNameInputBox.place(relx=0.4,rely=0.3,anchor='w')
userFirstNameLabel.place(relx=0.25,rely=0.3,anchor='center')
userSurnameInputBox.place(relx=0.4,rely=0.4,anchor='w')
userSurnameLabel.place(relx=0.25,rely=0.4,anchor='center')
userPasswordInputBox.place(relx=0.4,rely=0.5,anchor='w')
userPasswordLabel.place(relx=0.25,rely=0.5,anchor='center')
userPasswordConfirmationInputBox.place(relx=0.4,rely=0.6,anchor='w')
userPasswordConfirmationLabel.place(relx=0.22,rely=0.6, anchor='center')
signUpEnterButton.place(relx=0.5,rely=0.7,anchor='center')

# Creates an exit button
signUpExitButton = Button(signUpScreen, text="↩ Back", font=("Helvetica",BackEnd.fontSize-10), 
                          fg=BackEnd.fontColour,bg=BackEnd.backgroundColour2, borderwidth=3, relief='solid')
signUpExitButton.place(relx=0.05,rely=0.95,anchor="center") # Places the exit button

# Binds the function that checks sign up details to the enter key

def signUpCheck2(event): # Creates a copy of the check sign up function with an event parameter to check whenever the user clicks enter
    global userEmail
    global userFirstName
    global userSurname
    global userPassword
    global userPasswordConfirmation
    uet = userEmail.get()
    ufnt = userFirstName.get()
    ust = userSurname.get()
    upt = userPassword.get()
    upct = userPasswordConfirmation.get()
    # Checks if the inputs from the user are valid (not empty) to create an acccount
    if uet !="" and ufnt !="" and ust !="" and upt !="" and upct !="":
      if upt == upct:
            # If inputs are valid, and both password and password confirmation match, then 
            # insert new account into database
            conn = sqlite3.connect('NEAaccountDatabase.db')
            cursor = conn.cursor()
            # Checks if there is another account already with the email inputted by the user
            cursor.execute("SELECT email FROM Accounts WHERE email = (?)",(uet,))
            if cursor.fetchone():
                signUpScreenText.configure(text="Account with this email already exists\nGo to login")
            else:
                # Inserts user's account details into accounts database so their account can be saved
             cursor.execute('INSERT INTO Accounts (email, firstname, surname, password) VALUES (?,?,?,?)',(uet,ufnt,ust,upt)) 
                # If new account is successfully made, automatically let user access the software:
             signUpScreen.pack_forget() # Hides sign up screen
             softwareFunctionsMenu.pack(fill=BOTH, expand=True) # Loads the software functions main menu
             softwareFunctionsMenu.focus_set() # Sets focus on the software functions main menu
             BackEnd.currentScreen = softwareFunctionsMenu # Sets the 'Previous screen' variable to the software functions main menu
                # If new account is successfully made, automatically set the settings as the default settings
             cursor.execute('''SELECT userID FROM Accounts ORDER BY userID DESC LIMIT 1;''') # Finds the userID of the most recently made account
             BackEnd.currentUserID = cursor.fetchone()[0] # Sets the userID as the currentUserID
             cursor.execute('''INSERT INTO Settings (fontColour, fontSize, screenMagnification, backgroundColour1, backgroundColour2, userID) 
                            VALUES ('Black', 30, NULL, 'White', '#e5e5e5', (?))''', (BackEnd.currentUserID,))
             conn.commit()
             conn.close()

      else:
            signUpScreenText.configure(text="Password and Password Confirmation\ndo not match")
    else: 
        # Tells the user if the inputs are empty (therefore invalid)
        signUpScreenText.configure(text="Invalid. Please fill in all fields")

emailInputBox.bind('<Return>',signUpCheck2) # Binds the check log in function to entry boxes
userFirstNameInputBox.bind('<Return>',signUpCheck2)
userSurnameInputBox.bind('<Return>',signUpCheck2)
userPasswordInputBox.bind('<Return>',signUpCheck2)
userPasswordConfirmationInputBox.bind('<Return>',signUpCheck2)
signUpScreen.bind('<Return>', signUpCheck2) # Binds the check sign up function to the sign up screen

# Creates a function that shows / hides the password typed into the entry box by the user
def signUpShowHide1():
    global show1
    if show1 == False: # Checks if the password is being shown (False means it is not not being shown)
        userPasswordInputBox.configure(show='')
        signUpShowHideButton1.configure(text='Hide')
        show1 = True # Sets the show variable to true to show that the password is being shown
    else: # If the show1 variable isn't false, that means the password is being shown
        userPasswordInputBox.configure(show='*',)
        signUpShowHideButton1.configure(text='Show')
        show1 = False # Sets the show variable to false to show that the password is being hidden

# Creates a function that shows / hides the password confirmation typed into the entry box by the user
def signUpShowHide2(): # This function works just like showHide1 but instead shows / hides the password confirmation box
    global show2
    if show2 == False: 
        userPasswordConfirmationInputBox.configure(show='')
        signUpShowHideButton2.configure(text='Hide')
        show2 = True 
    else:
        userPasswordConfirmationInputBox.configure(show='*',)
        signUpShowHideButton2.configure(text='Show')
        show2 = False


signUpShowHideButton1 = Button(signUpScreen, text='Show', command=signUpShowHide1,
                               bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-12), borderwidth=3, relief='solid') # Creates a show / hide password button
show1 = False # A boolean variable to represent if the password is being shown or not
signUpShowHideButton2 = Button(signUpScreen, text='Show', command=signUpShowHide2,bg=BackEnd.backgroundColour2,
                               fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-12), borderwidth=3, relief='solid') # Creates a show / hide password confirmation button
show2 = False # A boolean variable to represent if the password confirmation is being shown or not

signUpShowHideButton1.place(relx=0.79,rely=0.5,anchor='w', relwidth=0.05) # Places the show / hide button
signUpShowHideButton2.place(relx=0.79,rely=0.6,anchor='w', relwidth=0.05) # Places the show / hide button
