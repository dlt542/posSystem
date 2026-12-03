# MODULE 2 ACCOUNT SETTINGS

# Imports modules / code from other files
import BackEnd
from BackEnd import *

# --------------------------------------------------------------------------------------------
# THE PASSWORD SCREEN BEFORE THE USER CAN ACCESS THE ACCOUNT SETTINGS

# Creates main text (label) on the screen
accountSettingsPasswordText = Label(accountSettingsPasswordScreen, text='Account Settings\n\nEnter Account Password 🔒', fg=BackEnd.fontColour,
                                          bg=BackEnd.backgroundColour1, font=('Helvetica', BackEnd.fontSize))
accountSettingsPasswordText.place(relx=0.5, rely=0.4, anchor='center') # Places the label

# Creates an input box for the user to enter their password
accountSettingsPassword = StringVar()
accountSettingsPasswordInputBox = Entry(accountSettingsPasswordScreen, textvariable=accountSettingsPassword, fg=BackEnd.fontColour,
                                        bg=BackEnd.backgroundColour2, font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
accountSettingsPasswordInputBox.place(relx=0.5, rely=0.6, anchor='center') # Places the input box

# Creates a function that checks if the password entered by the user is valid or not
def accountSettingsPasswordCheck1(currentUserID):
    global accountSettingsPassword
    conn = sqlite3.connect("NEAaccountDatabase.db")
    cursor = conn.cursor()
    # Gets the password of the current account logged in
    cursor.execute("""SELECT password FROM Accounts WHERE userID = (?)""", (currentUserID,))
    if cursor.fetchone()[0] == accountSettingsPassword.get(): # If the password from the database matches the user's input:
        accountSettingsPasswordScreen.pack_forget() # Hides the account settings password screen
        accountSettingsScreen.pack(fill='both', expand=True) # Displays the account settings screen
        accountSettingsScreen.focus_set() # Sets focus on the account settings screen
        retrieveEmailPassword() # Calls a function that retrieves the account email and password of the account
        accountSettingsMainText.configure(text='')
    else: # If the password doesn't match:
        # Notifies the user if the password is incorrect
        accountSettingsPasswordText.configure(text='...')
        accountSettingsPasswordText.after(800, lambda: accountSettingsPasswordText.configure(text='Incorrect Password. Try Again'))

# Creates a button for the user to enter the password
accountSettingsPasswordButton = Button(accountSettingsPasswordScreen, text='Enter', fg = BackEnd.fontColour, bg = BackEnd.backgroundColour2,
                                       font=('Helvetica', BackEnd.fontSize-10), command=lambda: accountSettingsPasswordCheck1(BackEnd.currentUserID)
                                       , borderwidth=3, relief='solid')
accountSettingsPasswordButton.place(relx=0.5, rely=0.7, anchor='center') # Places the button

# Creates the same password check function but instead excepts the 'enter' button as a form of input
def accountSettingsPasswordCheck2(event):
    global accountSettingsPassword
    conn = sqlite3.connect("NEAaccountDatabase.db")
    cursor = conn.cursor()
    # Gets the password of the current account logged in
    cursor.execute("""SELECT password FROM Accounts WHERE userID = (?)""", (BackEnd.currentUserID,))
    if cursor.fetchone()[0] == accountSettingsPassword.get(): # If the password from the database matches the user's input:
        accountSettingsPasswordScreen.pack_forget() # Hides the account settings password screen
        accountSettingsScreen.pack(fill='both', expand=True) # Displays the account settings screen
        accountSettingsScreen.focus_set() # Sets focus on the account settings screen
        retrieveEmailPassword() # Calls a function that retrieves the account email and password of the account
        accountSettingsMainText.configure(text='')
    else: # If the password doesn't match:
        # Notifies the user if the password is incorrect
        accountSettingsPasswordText.configure(text='...')
        accountSettingsPasswordText.after(800, lambda: accountSettingsPasswordText.configure(text='Incorrect Password. Try Again'))

accountSettingsPasswordInputBox.bind('<Return>', accountSettingsPasswordCheck2) # Binds the function to the enter key

# --------------------------------------------------------------------------------------------------

# THE ACCOUNT SETTINGS AFTER THE USER ENTERS THE PASSWORD CORRECTLY

# Creates text (labels) for the account settings screen
accountSettingsMainText = Label(accountSettingsScreen, text='', bg=BackEnd.backgroundColour1, fg=BackEnd.fontColour,
                                font=('Helvetica', BackEnd.fontSize+20, 'bold'))
userEmailLabel = Label(accountSettingsScreen, text='Account Email:', bg=BackEnd.backgroundColour1, fg=BackEnd.fontColour,
                       font=('Helvetica', BackEnd.fontSize-15))
userPassowrdLabel = Label(accountSettingsScreen, text='Account Password:', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour1,
                          font=('Helvetica', BackEnd.fontSize-15))
    # Places the labels on the account settings screen
accountSettingsMainText.place(relx=0.5, rely=0.1, anchor='center') 
userEmailLabel.place(relx=0.25, rely=0.4, anchor='e')
userPassowrdLabel.place(relx=0.25, rely=0.5, anchor='e')

# Creates input boxes for the user to change their email / password
accountEmail = StringVar() # A string variable that stores the current account's email
accountEmailInputBox = Entry(accountSettingsScreen, textvariable=accountEmail, fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                                     font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
accountEmailInputBox.place(relx=0.5, rely=0.4, anchor='center') # Places the input box on the screen

accountPassword = StringVar() # A string variable that stores the current account's password
accountPasswordInputBox = Entry(accountSettingsScreen, textvariable=accountPassword, fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                                        font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
accountPasswordInputBox.place(relx=0.5, rely=0.5, anchor='center') # Places the input box the screen

# Creates a function that retrives the email and password of the current account that is logged int
def retrieveEmailPassword():
    global accountEmail
    global accountPassword
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute("""SELECT email FROM Accounts WHERE userID = (?)""", (BackEnd.currentUserID,)) # Retrieves the email
    accountEmail.set(cursor.fetchone()[0]) # Updates the account email variable
    cursor.execute("""SELECT password FROM Accounts WHERE userID = (?)""", (BackEnd.currentUserID,)) # Retrieves the password
    accountPassword.set(cursor.fetchone()[0]) # Updates the account passowrd variable
    conn.commit()
    conn.close()

# Creates function that allows the user to update their email based on their input
def accountSettingsChangeEmail(newEmail, userID):
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute("""UPDATE Accounts SET email = (?) WHERE userID = (?)""", (newEmail, userID,)) # Updates the email in the database
    conn.commit()
    conn.close()
    accountSettingsMainText.configure(text='Email Successfully Updated!') # Alerts the user that their email has been updated

# Creates a button to allow the user to run the change email function
userEmailButton = Button(accountSettingsScreen, text='Update Email', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                                    command=lambda: accountSettingsChangeEmail(accountEmail.get(), BackEnd.currentUserID),
                                    font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
userEmailButton.place(relx=0.5, rely=0.7, anchor='center', relwidth=0.5) # Places the button

# Creates function that allows the user to update their password based on their input
def accountSettingsChangePassword(newPassword, userID):
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute("""UPDATE Accounts SET password = (?) WHERE userID = (?)""", (newPassword, userID)) # Updates the password in the database
    conn.commit()
    conn.close()
    accountSettingsMainText.configure(text='Password Successfully Updated!') # Alerts the user that their password has been updated

# Creates a button to allow the user to run the change password function
userPasswordButton = Button(accountSettingsScreen, text='Update Password', fg=BackEnd.fontColour,
                                       bg=BackEnd.backgroundColour2, font=('Helvetica', BackEnd.fontSize), 
                                       command=lambda: accountSettingsChangePassword(accountPassword.get(), BackEnd.currentUserID), borderwidth=3, relief='solid')
userPasswordButton.place(relx=0.5, rely=0.85, anchor='center', relwidth=0.5) # Places the button