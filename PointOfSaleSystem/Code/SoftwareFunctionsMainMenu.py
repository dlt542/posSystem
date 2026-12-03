# MODULE 1 SOFTWARE FUNCTIONS MAIN MENU

import BackEnd
import UserSignUpScreen
import UserLogInScreen
import ServiceMode
import AccountSettings
import CustomisationMode
from CustomisationMode import *
from BackEnd import * # Copies all the frames onto this file

# ---------------------------------------------------------------------------------------------------
try:
    # ADDING AESTHETICS TO THE FUNCTIONS MENU:
    # A random function is called to randomly select a bg image:
    BackEnd.backgroundImage2 = mainScreenImages[random.randint(0,11)] # Assigns a random photo as the background
    imagePath2 = os.path.join(script_dir, BackEnd.backgroundImage2)

    # Open and convert the image properly
    img2 = Image.open(imagePath2)
    # Resize image to fit window
    img2 = img2.resize((screenWidth, screenHeight), Image.LANCZOS)
    # Convert image to be suitable for Tkinter
    bgImage2 = ImageTk.PhotoImage(img2) 

    # Create a label to display the background image for the software functions menu screen
    bgLabel2 = Label(softwareFunctionsMenu, image=bgImage2)
    bgLabel2.place(relwidth=1, relheight=1)  # Cover the entire window

    # Keep a reference to prevent garbage collection
    bgLabel2.image = bgImage2
except: # Passes if the image doesn't load
    pass 
#-----------------------------------------------------------------------------------------------------

# Creates a function that loads the service mode screen
def serviceModeFunc():
    softwareFunctionsMenu.pack_forget() # Hides the functions menu screen
    serviceModeScreen.pack(fill='both', expand=True) # Displays the service mode screen
    serviceModeScreen.focus_set() # Sets focus to the service mode screen
    ServiceMode.categoryTable.update_idletasks() # Loads the categories table
    if len(ServiceMode.categoryTable.get_children()) > 0: # If the category table is already set:
        pass # Nothing happens
    else: # If the category table isn't set
        ServiceMode.retrieveCategories() # Calls the function that retrieves the saved menu categories
    # Clears exisiting rows in the tables
    ServiceModeTables.allTables = []
    for row in ServiceModeTables.availableTables.get_children():
        ServiceModeTables.availableTables.delete(row)
    for row in ServiceModeTables.bookedTables.get_children():
        ServiceModeTables.bookedTables.delete(row)
    for row in ServiceModeTables.unavailableTables.get_children():
        ServiceModeTables.unavailableTables.delete(row)
    BackEnd.currentScreen = serviceModeScreen # Updates the current screen variable

# Creates a function that loads the password screen for customisation mode
def customisationPasswordFunc():
    softwareFunctionsMenu.pack_forget() # Hides the functions menu screen
    customisationPasswordScreen.pack(fill='both', expand=True) # Displays the password screen
    customisationPasswordText.configure(text='Customisation Mode\n\nEnter Account Password 🔒')
    customisationPasswordScreen.focus_set() # Sets focus on the password screen
    customisationPasswordInputBox.focus_set()
    # Refreshes the table column in the table customisation screen
    for row in CustomisationModeTables.tablesTreeview.get_children():
        CustomisationModeTables.tablesTreeview.delete(row)
    CustomisationMode.searchCategoriesDropDown.place(relx=0.14, rely=0.05, anchor='nw') # Places the drop down menu
    BackEnd.currentScreen = customisationPasswordScreen # Updates the current screen variable

# Creates the buttons / text that to be displayed on the main menu screen
softwareFunctionsMenuText = Label(softwareFunctionsMenu, text='Functions', font=('Helvetica', BackEnd.fontSize+30),
                                  bg=BackEnd.backgroundColour1, fg=BackEnd.fontColour, borderwidth=3, relief='solid')
softwareFunctionsMenuText.place(relx=0.5, rely=0.05, anchor='center', relwidth=0.5) # Places the label
serviceMainMenuButton = Button(softwareFunctionsMenu, text='🍽️Service Mode', bg=BackEnd.backgroundColour2, command=serviceModeFunc,
                                   fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
serviceMainMenuButton.place(relx=0.5, rely=0.2, anchor='center', relwidth=0.5) # Places the button
customisationMainMenuButton = Button(softwareFunctionsMenu, text='🔨  Customise Menu / Tables', bg=BackEnd.backgroundColour2, command=customisationPasswordFunc, 
                                     fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
customisationMainMenuButton.place(relx=0.5, rely=0.45, anchor='center', relwidth=0.5) # Places the button
ordersArchiveMainMenuButton = Button(softwareFunctionsMenu, text='🗃️ Orders Archive', bg=BackEnd.backgroundColour2,
                                     fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
ordersArchiveMainMenuButton.place(relx=0.5, rely=0.7, anchor='center', relwidth=0.5) # Places the button

# Creates a function which allows the user to log out of their account and go back to the account menu screen
def accountLogOut():
    # Deletes the user's previous inputs if they choose to exit the page
    UserSignUpScreen.emailInputBox.delete(0,END)
    UserSignUpScreen.userFirstNameInputBox.delete(0,END)
    UserSignUpScreen.userSurnameInputBox.delete(0,END)
    UserSignUpScreen.userPasswordInputBox.delete(0,END)
    UserSignUpScreen.userPasswordConfirmationInputBox.delete(0,END)
    UserLogInScreen.emailLoginInputBox.delete(0,END)
    UserLogInScreen.passwordLoginInputBox.delete(0,END)
    UserSignUpScreen.signUpShowHideButton1.configure(text='Show')
    UserSignUpScreen.signUpShowHideButton2.configure(text='Show')
    UserSignUpScreen.userPasswordInputBox.configure(show='*')
    UserSignUpScreen.userPasswordConfirmationInputBox.configure(show='*')
    UserLogInScreen.logInShowHideButton.configure(text='Show')
    UserLogInScreen.passwordLoginInputBox.configure(show='*')
    # Changes the main text on screen to its original state:
    UserSignUpScreen.signUpScreenText.configure(text="Sign Up")
    UserLogInScreen.logInScreenText.configure(text="Log In")
    BackEnd.currentUserID = -1 # Resets the current userID to indicate no account is logged in now
    softwareFunctionsMenu.pack_forget() # Hides the functions menu
    accountMainMenu.pack(fill=BOTH,expand=True) # Loads the account main menu screen
    accountMainMenu.focus_set() # Sets focus to the accounts main menu
    BackEnd.currentScreen = accountMainMenu
    # Resets all the categories / items tables on the service mode screen
    for row in ServiceMode.categoryTable.get_children():
        ServiceMode.categoryTable.delete(row)
    for row in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(row)
    for row in ServiceMode.orderTable.get_children():
        ServiceMode.orderTable.delete(row)
    ServiceMode.selectedCategories = []
    ServiceMode.orderTableArray = []
    ServiceMode.unselectedItem = -1
    ServiceMode.orderTableTotalItems.configure(text='Items: 0')
    ServiceMode.orderTableTotalPrice.configure(text='Total: £0.00')
    # Resets customisation mode
    customisationPasswordInputBox.delete(0, END)

# Creates an log out function so the user can access the account menu again
softwareFunctionsLogOutButton = Button(softwareFunctionsMenu, text='⬅️ Log Out', font=("Helvetica",BackEnd.fontSize), 
                          fg=BackEnd.fontColour,bg=BackEnd.backgroundColour2, command=accountLogOut, borderwidth=3, relief='solid')
softwareFunctionsLogOutButton.place(relx=0.1,rely=0.93,anchor="center") # Places the exit button

# ----------------------------------------------------------------------------------------------------------------