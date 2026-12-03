# MODULE 2 SETTINGS MAIN MENU

# Imports variables and functions
import ScreenConfigurationSettings
import TextConfigurationSettings
import BackEnd
import AccountSettings
import SoftwareFunctionsMainMenu
from BackEnd import * # Copies the code from all the belows below
from TextConfigurationSettings import * 
from ScreenConfigurationSettings import *
from AccountSettings import *

# Creates a function that allows the user to exit the password screen
def exitPasswordScreenFunc(passwordScreen, nextScreen):
    passwordScreen.pack_forget() # Hides the password screen
    nextScreen.pack(fill='both', expand=True) # Displays the functions main menu
    nextScreen.focus_set() # Sets focus on the functions main menu
    AccountSettings.accountSettingsPasswordInputBox.delete(0, END) # Clears the input box
    SoftwareFunctionsMainMenu.customisationPasswordInputBox.delete(0, END) # Clears password input box

# Creates a button that allows the user to exit the account settings screen
exitAccountSettingsButton = Button(accountSettingsPasswordScreen, text='↩ Back', bg=BackEnd.backgroundColour2,
                                   fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-10), 
                                   command=lambda: exitPasswordScreenFunc(accountSettingsPasswordScreen, settingsMainMenu)
                                    , borderwidth=3, relief='solid')
exitAccountSettingsButton.place(relx=0.05,rely=0.95,anchor="center") # Places the button)

# Creates a button that allows the user to exit the customisation screen
exitCustomisationPasswordButton = Button(customisationPasswordScreen, text='↩ Back', bg=BackEnd.backgroundColour2,
                                         fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-10),
                                         command=lambda: exitPasswordScreenFunc(customisationPasswordScreen, softwareFunctionsMenu)
                                         , borderwidth=3, relief='solid')
exitCustomisationPasswordButton.place(relx=0.05,rely=0.95,anchor="center") # Places the button)

# Creates functions to display a specific frame (screen)
def screenConfigFunc():
    settingsMainMenu.pack_forget() # Hides the settings menu screen
    screenConfigScreen.pack(fill=BOTH, expand=True) # Displays the screen configuration screen
    screenConfigScreen.focus_set() # Sets focus to the screen configuration screen
        # Resets text on the screen:
    ScreenConfigurationSettings.customBackgroundColourSubLabel.configure(text="Enter a colour code (Don't forget the # at the start!)")
    ScreenConfigurationSettings.customVariablesColourSubLabel.configure(text="Enter a colour code (Don't forget the # at the start!)")
def textConfigFunc():
    settingsMainMenu.pack_forget() # Hides the settings menu screen
    textConfigScreen.pack(fill=BOTH, expand=True) # Displays the text configuration screen
    textConfigScreen.focus_set() # Sets focus to the text configuration screen
        # Resets text on the screen
    TextConfigurationSettings.customFontColourSubLabel.configure(text="Enter a colour code (Don't forget the # at the start!)")
def accountSettingsFunc():
    settingsMainMenu.pack_forget() # Hides the settings menu screen
    accountSettingsPasswordScreen.pack(fill=BOTH, expand=True) # Displays the account settings screen
    accountSettingsPasswordScreen.focus_set() # Sets focus to the account settings screen 
    AccountSettings.accountSettingsPasswordInputBox.focus_set()

# Creates buttons that will be displayed on the screen
    # Title label that should display the heading "Settings":
settingsMainMenuText = Label(settingsMainMenu, text='Settings', bg=BackEnd.backgroundColour1,
                                 fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize+30))
settingsMainMenuText.place(relx=0.5, rely=0.05, anchor='center') # Places the text
    # Screen configuration option:
screenConfigurationMenuButton = Button(settingsMainMenu, text='👩‍💻 Screen Configuration', bg=BackEnd.backgroundColour2, 
                                       fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize), command=screenConfigFunc, borderwidth=3, relief='solid')
screenConfigurationMenuButton.place(relx=0.5,rely=0.2, anchor='center', relwidth=0.5) # Places the button
    # Text configuration option:
textConfigurationMenuButton = Button(settingsMainMenu, text='📝 Text Configuration', bg=BackEnd.backgroundColour2, 
                                     fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize), command=textConfigFunc, borderwidth=3, relief='solid')
textConfigurationMenuButton.place(relx=0.5, rely=0.45, anchor='center', relwidth=0.5) # Places the button
    # Account configuration option:
accountSettingsMenuButton = Button(settingsMainMenu, text='🪪 Account Settings', bg=BackEnd.backgroundColour2, 
                                        fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize), command=accountSettingsFunc, borderwidth=3, relief='solid')
accountSettingsMenuButton.place(relx=0.5, rely=0.7, anchor='center', relwidth=0.5) # Places the button

# Creates an exit button for the settings main menu
settingsMainMenuExitButton = Button(settingsMainMenu, text="↩ Back", 
                                    command= lambda: exitPageFunc(BackEnd.currentScreen, settingsMainMenu), 
                                    # I used "lambda" to allow parameters to be passed into a command
                                    font=("Helvetica",BackEnd.fontSize-10), fg=BackEnd.fontColour,bg=BackEnd.backgroundColour2
                                    , borderwidth=3, relief='solid')
settingsMainMenuExitButton.place(relx=0.05,rely=0.95,anchor="center") # Places the button

