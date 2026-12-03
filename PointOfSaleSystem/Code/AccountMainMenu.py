# MODULE 2.3 ACCOUNT MAIN MENU

# Imports code from other files
import BackEnd
import UserLogInScreen
import UserSignUpScreen
import ServiceMode
from BackEnd import * 
from UserLogInScreen import *
from UserSignUpScreen import *
from TextConfigurationSettings import *
from SettingsMainMenu import *
from SoftwareFunctionsMainMenu import *

# ---------------------------------------------------------------------------------------------------
# ADDING AESTHETICS TO THE MAIN SCREEN:
try:
    BackEnd.backgroundImage1 = mainScreenImages[random.randint(0,11)] # Assigns a random photo as the background
        # Uses while loop to ensure the account menu background isn't the same as the functions menu background
    while BackEnd.backgroundImage2 == BackEnd.backgroundImage1:
            BackEnd.backgroundImage1 = mainScreenImages[random.randint(0,11)]
    imagePath1 = os.path.join(script_dir, BackEnd.backgroundImage1) # A random function is called to randomly select a bg image

    # Open and convert the image properly
    img1 = Image.open(imagePath1)

    # Resize image to fit window
    img1 = img1.resize((screenWidth, screenHeight), Image.LANCZOS)  

    # Convert image to be suitable for Tkinter
    bgImage1 = ImageTk.PhotoImage(img1) 

    # Create a label to display the background image for the account main menu screen
    bgLabel1 = Label(accountMainMenu, image=bgImage1)
    bgLabel1.place(relwidth=1, relheight=1)  # Cover the entire window

    # Keep a reference to prevent garbage collection
    bgLabel1.image = bgImage1  
except: # Passes if the image doesn't load
     pass 

# ADDING RANDOMLY GENERATED SLOAGANS TO THE MAIN SCREEN:
# Creates randomly generated subheadings
mainScreenSubheadings = ['Simple POS, Powerful Results', 'Get Started Quickly, Grow Easily', 'Smarter Operations, Faster Orders',
                         'Easy POS: Designed For You', 'POS Simplified, Work Simplified', "User-Friendly And Restaurant-Ready",
                         "Unlock Your Restaurant's Potential With Us", "The POS That Keeps Pace With Your Kitchen",
                         'The POS That Drives Your Business Forward', 'Your Reliable Partner For Food Service']

mainScreenSubText = Label(accountMainMenu, text=mainScreenSubheadings[random.randint(0,9)], font=('Helvetica', BackEnd.fontSize-10, 'bold'),
                          fg=BackEnd.fontColour, bg=BackEnd.backgroundColour1, borderwidth=3, relief='solid')
mainScreenSubText.place(relx=0.5, rely=0.19, anchor='center') # Places the button

# ------------------------------------------------------------------------------------------------------------------------
# Creates main menu screen and the variables (text / buttons) within it
accountMainMenu.focus_set() # Focuses on the main menu screen
mainScreenText = Label(accountMainMenu, text=" Restaurant Point of Sale 🍴", font=("Helvetica", BackEnd.fontSize+20, "bold"),
                        fg=BackEnd.fontColour, bg=BackEnd.backgroundColour1, borderwidth=3, relief='solid')
mainScreenText.place(relx=0.5,rely=0.1, anchor='center') # Places the button

# Creates an exit function for if the user wants to exit the sign up / log in screen
# Deletes / discards all the inputs the user has given if they choose to exit the screen
def accountMainMenuExitPage():
    # Hides the current screen being displayed
    signUpScreen.pack_forget()
    logInScreen.pack_forget()
    # Deletes the user's previous inputs if they choose to exit the page
    emailInputBox.delete(0,END)
    userFirstNameInputBox.delete(0,END)
    userSurnameInputBox.delete(0,END)
    emailLoginInputBox.delete(0,END)
    userPasswordInputBox.delete(0,END)
    userPasswordConfirmationInputBox.delete(0,END)
    passwordLoginInputBox.delete(0,END)
    signUpShowHideButton1.configure(text='Show')
    signUpShowHideButton2.configure(text='Show')
    userPasswordInputBox.configure(show='*')
    userPasswordConfirmationInputBox.configure(show='*')
    logInShowHideButton.configure(text='Show')
    passwordLoginInputBox.configure(show='*')
    # Changes the main text on screen to its original state:
    signUpScreenText.configure(text="Sign Up")
    logInScreenText.configure(text="Log In")
    accountMainMenu.pack(fill=BOTH,expand=True) # Loads the account main menu screen
    accountMainMenu.focus_set() # Sets focus to the accounts main menu
    BackEnd.currentScreen = accountMainMenu
    
UserSignUpScreen.signUpExitButton.configure(command=accountMainMenuExitPage)
UserLogInScreen.logInExitButton.configure(command=accountMainMenuExitPage)

# Defines functions: sign up, log in and exit
def logInFunc():
    logInScreen.pack(fill=BOTH,expand=True)
    logInScreen.focus_set() # Focuses on the log in screen
    UserLogInScreen.emailLoginInputBox.focus_set()
    BackEnd.currentScreen = logInScreen
    accountMainMenu.pack_forget()
def signUpFunc():
    signUpScreen.pack(fill=BOTH,expand=True)
    signUpScreen.focus_set() # Focuses on the sign up screen
    UserSignUpScreen.emailInputBox.focus_set()
    BackEnd.currentScreen = signUpScreen
    accountMainMenu.pack_forget()
def exitFunc():
    root.quit()
# Defines the function that loads the settings options screen
def settingsFunc():
    # Hides the current displayed frame (page):
    BackEnd.currentScreen.pack_forget()
    screenConfigScreen.pack_forget()
    textConfigScreen.pack_forget()
    accountSettingsScreen.pack_forget()
    accountSettingsPasswordScreen.pack_forget()
    customisationMainMenuScreen.pack_forget()
    softwareFunctionsMenu.pack_forget()
    # Loads the settings screen
    if BackEnd.currentUserID < 0: # If there isn't an account logged in, hide the account settings button
         SettingsMainMenu.accountSettingsMenuButton.place_forget()
    else: # If there is, display the account settings button
         SettingsMainMenu.accountSettingsMenuButton.place(relx=0.5, rely=0.7, anchor='center', relwidth=0.5) # Places the button
         SettingsMainMenu.accountSettingsPasswordText.configure(text='Account Settings\n\nEnter Account Password 🔒')
         SoftwareFunctionsMainMenu.customisationPasswordText.configure(text='Customisation Mode\n\nEnter Account Password 🔒')
    AccountSettings.accountSettingsPasswordInputBox.delete(0, END)
    settingsMainMenu.pack(fill=BOTH, expand=True)
    settingsMainMenu.focus_set() # Sets focus to the settings screen
# Create buttons to be displayed on the menu screen
exitApplicationButton = Button(accountMainMenu, text="↩   Exit     ", command = exitFunc, 
                               font=('Helvetica', BackEnd.fontSize), bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                               borderwidth=3, relief='solid')
exitApplicationButton.place(relx=0.5,rely=0.8,anchor='center', relwidth=0.25) # Places exit button

signUpButton = Button(accountMainMenu, text=" 👤 Sign Up", command=signUpFunc, font=("Helvetica",BackEnd.fontSize), 
                      bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour, borderwidth=3, relief='solid')
signUpButton.place(relx=0.5,rely=0.4,anchor='center', relwidth=0.25) # Places sign up button

logInButton = Button(accountMainMenu, text=" ➜  Log In   ", command=logInFunc, font=("Helvetica",BackEnd.fontSize), 
                     bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour, borderwidth=3, relief='solid')
logInButton.place(relx=0.5,rely=0.6,anchor='center',  relwidth=0.25) # Places log in button

settingsButton = Button(root, text='⚙️', command=settingsFunc, font=('Helvetica',BackEnd.fontSize), 
                        bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour, borderwidth=3, relief='solid')
settingsButton.place(relx=0.96,rely=0.945,anchor='center') # Places the settings button

accountMainMenu.pack(fill=BOTH, expand=True) # Loads the account main menu screen

def accountMainMenuExitPage2(event): # Creates a copy of the exit page function with an event parameter to check 
                                     # whenever the user clicks esc
# Deletes / discards all the inputs the user has given if they choose to exit the screen
    # Hides the current screen being displayed
    signUpScreen.pack_forget()
    logInScreen.pack_forget()
    # Deletes the user's previous inputs if they choose to exit the page
    emailInputBox.delete(0,END)
    userFirstNameInputBox.delete(0,END)
    userSurnameInputBox.delete(0,END)
    emailLoginInputBox.delete(0,END)
    userPasswordInputBox.delete(0,END)
    userPasswordConfirmationInputBox.delete(0,END)
    passwordLoginInputBox.delete(0,END)
    signUpShowHideButton1.configure(text='Show')
    signUpShowHideButton2.configure(text='Show')
    userPasswordInputBox.configure(show='*')
    userPasswordConfirmationInputBox.configure(show='*')
    logInShowHideButton.configure(text='Show')
    passwordLoginInputBox.configure(show='*')
    # Changes the main text on screen to its original state:
    signUpScreenText.configure(text="Sign Up")
    logInScreenText.configure(text="Log In")
    accountMainMenu.pack(fill=BOTH,expand=True) # Loads the account main menu screen
    accountMainMenu.focus_set() # Sets focus to the accounts main menu
    BackEnd.currentScreen = accountMainMenu

emailInputBox.bind('<Escape>', accountMainMenuExitPage2) # Binds all the input boxes to the function that allows the user to exit-
userFirstNameInputBox.bind('<Escape>', accountMainMenuExitPage2) #-the page if they press esc
userSurnameInputBox.bind('<Escape>', accountMainMenuExitPage2)
userPasswordInputBox.bind('<Escape>', accountMainMenuExitPage2)
userPasswordConfirmationInputBox.bind('<Escape>', accountMainMenuExitPage2)
emailLoginInputBox.bind('<Escape>', accountMainMenuExitPage2)
passwordLoginInputBox.bind('<Escape>', accountMainMenuExitPage2)
logInScreen.bind('<Escape>', accountMainMenuExitPage2)
signUpScreen.bind('<Escape>', accountMainMenuExitPage2)

# Binds the exit application function to the exit button to make it more convenient for the user
def exitFunc2(event):
    root.quit()
accountMainMenu.bind('<Escape>', exitFunc2)

mainloop() # Keeps the window open and listens for any events or user interactions
