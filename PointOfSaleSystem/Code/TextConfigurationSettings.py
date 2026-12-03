# MODULE 2.2 TEXT CONFIGURATION

# Imports variables and functions
import UserSignUpScreen
import UserLogInScreen
import SettingsMainMenu
import SoftwareFunctionsMainMenu
import BackEnd
import ScreenConfigurationSettings
import AccountSettings
import ServiceMode
import ServiceModeTables
from BackEnd import * # Copies all the frames onto this file

# Creates a label for the collection of font colours
fontBoxLabel = Label(textConfigScreen, text='Font Colour', font=('Helvetica', BackEnd.fontSize), bg=BackEnd.backgroundColour1, 
                     fg=BackEnd.fontColour)
fontBoxLabel.place(relx=0.09,rely=0.05,anchor='w') # Places the variable

# Creates a function that changes the font size in every frame
def changeFontSize(num):
          # Changes the font size on the text configuration screen
     variables = [w for w in textConfigScreen.winfo_children() if isinstance(w, Entry) or isinstance(w, Label)]
     for variable in variables:
               variable.configure(font=('Helvetica', 30+num))
     setFontSizeButton.configure(font=('Helvetica', 20+num))
     resetFontSizeButton.configure(font=('Helvetica', 20+num))
     setCustomFontColourButton.configure(font=('Helvetica', 20+num))
     customFontColourSubLabel.configure(font=('Helvetica', 13+num, 'bold'))
     deleteCustomFontColourButton.configure(font=('Helvetica', 20+num))
          # Changes the font size on the screen configuration screen
     ScreenConfigurationSettings.BackgroundColour1BoxLabel.configure(font=('Helvetica', 30+num))
     ScreenConfigurationSettings.BackgroundColour2BoxLabel.configure(font=('Helvetica', 30+num))
     ScreenConfigurationSettings.customBackgroundColourInputBox.configure(font=('Helvetica', 30+num))
     ScreenConfigurationSettings.setCustomBackgroundColourButton.configure(font=('Helvetica', 20+num))
     ScreenConfigurationSettings.customBackgroundColourLabel.configure(font=('Helvetica', 30+num))
     ScreenConfigurationSettings.customBackgroundColourSubLabel.configure(font=('Helvetica', 13+num, 'bold'))
     ScreenConfigurationSettings.setCustomVariablesColourButton.configure(font=('Helvetica', 20+num))
     ScreenConfigurationSettings.customVariablesColourInputBox.configure(font=('Helvetica', 30+num))
     ScreenConfigurationSettings.customVariablesColourLabel.configure(font=('Helvetica', 30+num))
     ScreenConfigurationSettings.customVariablesColourSubLabel.configure(font=('Helvetica', 13+num, 'bold'))
     ScreenConfigurationSettings.deleteCustomVariablesColourButton.configure(font=('Helvetica', 20+num))
     ScreenConfigurationSettings.deleteCustomBackgroundColourButton.configure(font=('Helvetica', 20+num))
          # Changes the font size on the account main menu screen
     variables = [w for w in accountMainMenu.winfo_children() if isinstance(w, Button)]
     for variable in variables:
          variable.configure(font=('Helvetica', 30+num))
     variables = [w for w in accountMainMenu.winfo_children() if isinstance(w, Label)]
     variables[2].configure(font=('Helvetica', 50+num, 'bold')) # Updates the main text on the screen
     variables[1].configure(font=('Helvetica', 20+num, 'bold')) # Updates the sub text on the screen
     variables = [w for w in accountMainMenu.winfo_children() if isinstance(w, Canvas)]
     for variable in variables:
          variable.configure(font=('Helvetica', 30+num))
          # Changes the font size on the sign up screen
     variables = [w for w in signUpScreen.winfo_children() if isinstance(w, Entry) or isinstance(w, Label)]
     for variable in variables:
               variable.configure(font=('Helvetica', 25+num))  
     UserSignUpScreen.signUpScreenText.configure(font=('Helvetica', 30+num, 'bold')) 
     UserSignUpScreen.signUpExitButton.configure(font=('Helvetica', 20+num))  
     UserSignUpScreen.signUpEnterButton.configure(font=('Helvetica', 20+num))
          # Changes the font size on the log in screen
     variables = [w for w in logInScreen.winfo_children() if isinstance(w, Entry) or isinstance(w, Label)]
     for variable in variables:
               variable.configure(font=('Helvetica', 25+num)) 
     UserLogInScreen.logInScreenText.configure(font=('Helvetica', 30+num, 'bold'))
     UserLogInScreen.logInExitButton.configure(font=('Helvetica', 20+num))
     UserLogInScreen.logInEnterButton.configure(font=('Helvetica', 20+num))
          # Changes the font size on the settings main menu
     variables = [w for w in settingsMainMenu.winfo_children() if isinstance(w, Button)]
     for variable in variables:
               variable.configure(font=('Helvetica', 30+num))
     SettingsMainMenu.settingsMainMenuExitButton.configure(font=('Helvetica', 20+num))
     SettingsMainMenu.settingsMainMenuText.configure(font=('Helvetica', 60+num))
          # Changes the font size on the software functions main menu
     variables = [w for w in softwareFunctionsMenu.winfo_children() if isinstance(w, Button)]
     for variable in variables:
               variable.configure(font=('Helvetica', 30+num))
     SoftwareFunctionsMainMenu.softwareFunctionsMenuText.configure(font=('Helvetica', 60+num))   
          # Changes the font size on the account settings screen
     variables = [w for w in accountSettingsPasswordScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry) or isinstance(w, Label)]
     for variable in variables:
               variable.configure(font=('Helvetica', 30+num))
     AccountSettings.accountSettingsPasswordButton.configure(font=('Helvetica', 20+num))
     variables = [w for w in accountSettingsScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry) or isinstance(w, Label)]
     for variable in variables:
               variable.configure(font=('Helvetica', 30+num))
     AccountSettings.userEmailLabel.configure(font=('Helvetica', 15+num))
     AccountSettings.userPassowrdLabel.configure(font=('Helvetica', 15+num))
     AccountSettings.accountSettingsMainText.configure(font=('Helvetica', 50+num, 'bold'))
     SettingsMainMenu.exitAccountSettingsButton.configure(font=('Helvetica', 20+num))
          # Changes the font size on the service mode screen
     ServiceMode.style.configure('Treeview.Heading', font=('Helvetica', 15+num, 'bold'))
     ServiceMode.style.configure('Treeview', font=('Helvetica', 12+num))
     ServiceMode.orderTableStyle.configure('orderTableStyle.Treeview', font=('Helvetica', 12+num))
     ServiceMode.orderTableStyle.configure('orderTableStyle.Treeview.Heading', font=('Helvetica', 15+num, 'bold'))
     ServiceMode.exitServiceModeButton.configure(font=('Helvetica', 20+num))
     ServiceMode.orderTableTotalItems.configure(font=('Helvetica', 30+num))
     ServiceMode.orderTableTotalPrice.configure(font=('Helvetica', 30+num))
     ServiceMode.serviceModeTablesButton.configure(font=('Helvetica', 20+num))
          # Changes the font size on the service mode tables screen
     ServiceModeTables.tablesStyle.configure('tableStyle.Treeview.Heading', font=('Helvetica', 15+num, 'bold'))
     ServiceModeTables.tablesStyle.configure('tableStyle.Treeview', font=('Helvetica', 12+num))
          # Changes the font size on the customisation mode screen
     SettingsMainMenu.exitCustomisationPasswordButton.configure(font=('Helvetica', 20+num))
     variables = [w for w in customisationPasswordScreen.winfo_children() if isinstance(w, Entry) or isinstance(w, Label)]
     for variable in variables:
               variable.configure(font=('Helvetica', 30+num))
     SoftwareFunctionsMainMenu.customisationPasswordButton.configure(font=('Helvetica', 20+num))

# Creates a function that changes the font colour in every frame
def changeFontColour(fontColour, button, tickColour):
     BackEnd.fontColour = fontColour
          # Changes the font colour on the text configuration screen
     variables = [w for w in textConfigScreen.winfo_children() if isinstance(w, Scale)]
     for variable in variables:
          variable.configure(fg=fontColour)
     # ------------------------------------------------------------------------------------
     # Changes the tick colour on the buttons to indicate which colour has been selected:
     variables = [w for w in textConfigScreen.winfo_children() if isinstance(w, Button)]
     for variable in variables:
          variable.configure(fg=variable.cget("bg"))
     # -------------------------------------------------------------------------------------
     button.configure(fg=tickColour)
     setFontSizeButton.configure(fg=fontColour)
     resetFontSizeButton.configure(fg=fontColour)
     fontBoxLabel.configure(fg=fontColour)
     customFontColourInputBox.configure(fg=fontColour)
     setCustomFontColourButton.configure(fg=fontColour)
     customFontColourLabel.configure(fg=fontColour)
     customFontColourSubLabel.configure(fg=fontColour)
     deleteCustomFontColourButton.configure(fg=fontColour)
     fontSizeScaleLabel.configure(fg=fontColour)
          # Changes the font colour on the root window
     variables = [w for w in root.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the functions main menu
     variables = [w for w in softwareFunctionsMenu.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the settings main menu
     variables = [w for w in settingsMainMenu.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the log in screen
     variables = [w for w in logInScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the sign up screen
     variables = [w for w in signUpScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the account main menu screen
     variables = [w for w in accountMainMenu.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the screen configuration screen
     ScreenConfigurationSettings.customBackgroundColourInputBox.configure(fg=fontColour)
     ScreenConfigurationSettings.setCustomBackgroundColourButton.configure(fg=fontColour)
     ScreenConfigurationSettings.customVariablesColourInputBox.configure(fg=fontColour)
     ScreenConfigurationSettings.setCustomVariablesColourButton.configure(fg=fontColour)
     ScreenConfigurationSettings.deleteCustomVariablesColourButton.configure(fg=fontColour)
     ScreenConfigurationSettings.deleteCustomBackgroundColourButton.configure(fg=fontColour)
     variables = [w for w in screenConfigScreen.winfo_children() if isinstance(w, Label)  or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the account settings screen
     variables = [w for w in accountSettingsPasswordScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour) 
     variables = [w for w in accountSettingsScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)      
          # Changes the font colour on the service mode screen
     ServiceMode.categoryTable.tag_configure('selectedRow', foreground=fontColour)
     ServiceMode.categoryTable.tag_configure('unselectedRow', foreground=fontColour)
                # Clears category and item table first:
     for item in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(item)
     for item in ServiceMode.categoryTable.get_children():
          ServiceMode.categoryTable.item(item, tags='unselectedRow')
     # -------------------------------------------------------------
     ServiceMode.style.map("Treeview", 
    background=[("selected", BackEnd.backgroundColour2)], 
    foreground=[("selected", fontColour)])
     ServiceMode.selectedCategories = []
     variables = [w for w in serviceModeScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)  
     ServiceMode.style.configure("itemTableStyle.Treeview",foreground=fontColour)
     ServiceMode.style.configure('Treeview.Heading',
                foreground=fontColour,
                background=BackEnd.backgroundColour2)
     ServiceMode.style.configure("Vertical.TScrollbar",  
                                 arrowcolour=fontColour)
     ServiceMode.orderTableStyle.configure("orderTableStyle.Treeview", 
                foreground = fontColour)
     ServiceMode.orderTableStyle.configure('orderTableStyle.Treeview.Heading',
                foreground = fontColour)
          # Changes the font colour on the service mode tables screen
     ServiceModeTables.tablesStyle.configure("tableStyle.Treeview", foreground=fontColour)
     ServiceModeTables.tablesStyle.configure("tableStyle.Treeview.Heading", foreground=fontColour)
     variables = [w for w in serviceModeTablesScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button)]
     for variable in variables:
          variable.configure(fg=fontColour)
     variables = [w for w in ServiceModeTables.tableStatusCanvas.winfo_children() if isinstance(w, Label) or isinstance(w, Button)]
     for variable in variables:
          variable.configure(fg=fontColour)
     ServiceModeTables.tablesStyle.map('tableStyle.Treeview',  background=[('selected', BackEnd.backgroundColour1)], foreground=[('selected', fontColour)])
     ServiceModeTables.tableStatusDropDown.configure(fg=fontColour, activeforeground=fontColour)
     ServiceModeTables.tableStatusDropDown['menu'].configure(fg=fontColour, activeforeground=fontColour)
          # Changes the font colour on the customisation mode screen
     variables = [w for w in customisationPasswordScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)  
     
     # Creates the preset font colours that the user can choose from:
whiteFontButton = Button(textConfigScreen, text='✔️', bg='White', fg='White', command=lambda: changeFontColour('White', whiteFontButton, 'Black'), borderwidth=3, relief='solid')
whiteFontButton.place(relx=0.11, rely=0.2, anchor='center') # Places the button
blackFontButton = Button(textConfigScreen, text='✔️', bg='Black', fg='White', command=lambda: changeFontColour('Black', blackFontButton, 'White'), borderwidth=3, relief='solid')
blackFontButton.place(relx=0.11, rely=0.25, anchor='center') # Places the button
redFontButton = Button(textConfigScreen, text='✔️', bg='red', fg='red', command=lambda: changeFontColour('Red', redFontButton, 'Black'), borderwidth=3, relief='solid')
redFontButton.place(relx=0.15,rely=0.2,anchor='center') # Places the button
blueFontButton = Button(textConfigScreen,text='✔️', bg='blue', fg='blue', command=lambda: changeFontColour('Blue', blueFontButton, 'Black'), borderwidth=3, relief='solid')
blueFontButton.place(relx=0.19, rely=0.2, anchor='center') # Places the button
greenFontButton = Button(textConfigScreen, text='✔️', bg='green', fg='green', command=lambda: changeFontColour('Green', greenFontButton, 'Black'), borderwidth=3, relief='solid')
greenFontButton.place(relx=0.23, rely=0.2, anchor='center') # Places the button
grayFontButton = Button(textConfigScreen, text='✔️', bg='gray', fg='gray', command=lambda: changeFontColour('gray', grayFontButton, 'Black'), borderwidth=3, relief='solid')
grayFontButton.place(relx=0.27, rely=0.2, anchor='center') # Places the button
yellowFontButton = Button(textConfigScreen, text='✔️', bg='Yellow', fg='Yellow', command=lambda: changeFontColour('Yellow', yellowFontButton, 'Black'), borderwidth=3, relief='solid')
yellowFontButton.place(relx=0.31, rely=0.2, anchor='center') # Places the button
orangeFontButton = Button(textConfigScreen, text='✔️', bg='#FFA500', fg='#FFA500', command=lambda: changeFontColour('#FFA500', orangeFontButton, 'Black'), borderwidth=3, relief='solid')
orangeFontButton.place(relx=0.15, rely=0.25, anchor='center') # Places the button
purpleFontButton = Button(textConfigScreen, text='✔️', bg='#BB2AC3', fg='#BB2AC3', command=lambda: changeFontColour('#BB2AC3', purpleFontButton, 'Black'), borderwidth=3, relief='solid')
purpleFontButton.place(relx=0.19, rely=0.25, anchor='center') # Places the button
creamFontButton = Button(textConfigScreen, text='✔️', bg='#FFFDD0', fg='#FFFDD0', command=lambda: changeFontColour('#FFFDD0', creamFontButton, 'Black'), borderwidth=3, relief='solid')
creamFontButton.place(relx=0.23, rely=0.25, anchor='center') # Places the button
brownFontButton = Button(textConfigScreen, text='✔️', bg='#663300', fg='#663300', command=lambda: changeFontColour('#663300', brownFontButton, 'Black'), borderwidth=3, relief='solid')
brownFontButton.place(relx=0.27, rely=0.25, anchor='center') # Places the button
pinkFontButton = Button(textConfigScreen, text='✔️', bg='Pink', fg='Pink', command=lambda: changeFontColour('Pink', pinkFontButton, 'Black'), borderwidth=3, relief='solid')
pinkFontButton.place(relx=0.31, rely=0.25, anchor='center') # Places te button

# A function that converts the parameter passed in the 'changeFontSize' function into a percentage (0-100)
def convertScale(scaleNum):
      scaleNum = scaleNum / 100
      scaleNum = scaleNum * 20
      scaleNum -= 10
      return int(scaleNum)
# A function that resets the font size to the default size
def resetScale():
      global scaleValue
      changeFontSize(0)
      scaleValue.set(value=50)

# Creates a scale for the user to configure the font sizes
scaleValue = DoubleVar(value=50)
fontSizeScale = Scale(textConfigScreen, from_=0, to=100, orient="horizontal", variable=scaleValue, bg=BackEnd.backgroundColour1,
    fg=BackEnd.fontColour, troughcolor=BackEnd.backgroundColour2, font=('Helvetica', BackEnd.fontSize, 'bold'), highlightthickness=0,
    length=400, width=60)    
fontSizeScale.place(relx=0.5, rely=0.6, anchor='center', relwidth=0.5)

# Creates a button to allow the user to set the font size
setFontSizeButton = Button(textConfigScreen, text='Set Font Size', font=('Helvetica', BackEnd.fontSize-10), 
                           bg=BackEnd.backgroundColour2, command=lambda: (changeFontSize(convertScale(scaleValue.get())))
                           , borderwidth=3, relief='solid')
setFontSizeButton.place(relx=0.5, rely=0.7, anchor='center', relwidth=0.25) # Places the button
# Creates a button to allow the user to reset the font size to the default size
resetFontSizeButton = Button(textConfigScreen, text="Reset Font Size", font=('Helvetica', BackEnd.fontSize-10), command= resetScale,
                       fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2, borderwidth=3, relief='solid')
resetFontSizeButton.place(relx=0.5, rely=0.8, anchor='center', relwidth=0.25) # Places the button
# Creates a label for the font size scale
fontSizeScaleLabel = Label(textConfigScreen, text='Font Size', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour1,
                           font=('Helvetica', BackEnd.fontSize))
fontSizeScaleLabel.place(relx=0.5, rely=0.5, anchor='center') # Places the label

# ----------------------------------------------------------------------------------------------------------

# Creates a function to allow the user to customise the font colour with a specific hex code of their choice
def customiseFontColour(fontColour):
 if len(customFontColour.get()) > 0: # Checks if the entry box is empty or not
  try: # The 'Try' statement tests if the code will run successfully with the given parameter
     BackEnd.fontColour = fontColour
     customFontColourSubLabel.configure(text="Colour successfully applied!")
          # Changes the font colour on the text configuration screen
     variables = [w for w in textConfigScreen.winfo_children() if isinstance(w, Scale) or isinstance(w, Button) or isinstance(w, Entry) or isinstance(w, Label)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # --------------------------------------------------------------------------------
     # Changes the tick colour on the buttons to indicate which colour has been selected:
     whiteFontButton.configure(fg=whiteFontButton.cget("bg"))
     blackFontButton.configure(fg=blackFontButton.cget("bg"))
     redFontButton.configure(fg=redFontButton.cget("bg"))
     blueFontButton.configure(fg=blueFontButton.cget("bg"))
     greenFontButton.configure(fg=greenFontButton.cget("bg"))
     grayFontButton.configure(fg=grayFontButton.cget("bg"))
     yellowFontButton.configure(fg=yellowFontButton.cget("bg"))
     orangeFontButton.configure(fg=orangeFontButton.cget("bg"))
     purpleFontButton.configure(fg=purpleFontButton.cget("bg"))
     creamFontButton.configure(fg=creamFontButton.cget("bg"))
     brownFontButton.configure(fg=brownFontButton.cget("bg"))
     pinkFontButton.configure(fg=pinkFontButton.cget("bg"))
     # ---------------------------------------------------------------------------------
          # Changes the font colour on the root window
     variables = [w for w in root.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the functions main menu
     variables = [w for w in softwareFunctionsMenu.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the settings main menu
     variables = [w for w in settingsMainMenu.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the log in screen
     variables = [w for w in logInScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the sign up screen
     variables = [w for w in signUpScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the account main menu screen
     variables = [w for w in accountMainMenu.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the screen configuration screen
     ScreenConfigurationSettings.setCustomBackgroundColourButton.configure(fg=fontColour)
     ScreenConfigurationSettings.customBackgroundColourInputBox.configure(fg=fontColour)
     ScreenConfigurationSettings.setCustomVariablesColourButton.configure(fg=fontColour)
     ScreenConfigurationSettings.customVariablesColourInputBox.configure(fg=fontColour)
     ScreenConfigurationSettings.deleteCustomVariablesColourButton.configure(fg=fontColour)
     ScreenConfigurationSettings.deleteCustomBackgroundColourButton.configure(fg=fontColour)
     variables = [w for w in screenConfigScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the account settings screen
     variables = [w for w in accountSettingsPasswordScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour) 
     variables = [w for w in accountSettingsScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)
          # Changes the font colour on the service mode screen
     ServiceMode.categoryTable.tag_configure('selectedRow', foreground=fontColour)
     ServiceMode.categoryTable.tag_configure('unselectedRow', foreground=fontColour)
           # Clears category and item table first:
     for item in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(item)
     for item in ServiceMode.categoryTable.get_children():
          ServiceMode.categoryTable.item(item, tags='unselectedRow')
     # -------------------------------------------------------------
     ServiceMode.style.map("Treeview", 
    background=[("selected", BackEnd.backgroundColour2)], 
    foreground=[("selected", fontColour)])
     ServiceMode.style.configure('Treeview.Heading', foreground=fontColour)
     ServiceMode.selectedCategories = []
     variables = [w for w in serviceModeScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)  
     ServiceMode.style.configure("itemTableStyle.Treeview",foreground=fontColour)
     ServiceMode.style.configure('Treeview.Heading',
                foreground=fontColour,
                background=BackEnd.backgroundColour2)
     ServiceMode.style.configure("Vertical.TScrollbar",  
                                 arrowcolour=fontColour)
     ServiceMode.orderTableStyle.configure("orderTableStyle.Treeview", 
                foreground = fontColour)
     ServiceMode.orderTableStyle.configure('orderTableStyle.Treeview.Heading',
                foreground = fontColour)
          # Changes the font colour on the service mode tables screen
     ServiceModeTables.tablesStyle.configure("tableStyle.Treeview", foreground=fontColour)
     ServiceModeTables.tablesStyle.configure("tableStyle.Treeview.Heading", foreground=fontColour)
     variables = [w for w in serviceModeTablesScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button)]
     for variable in variables:
          variable.configure(fg=fontColour)
     ServiceModeTables.tablesStyle.map('tableStyle.Treeview',  background=[('selected', BackEnd.backgroundColour1)], foreground=[('selected', fontColour)])
     variables = [w for w in ServiceModeTables.tableStatusCanvas.winfo_children() if isinstance(w, Label) or isinstance(w, Button)]
     for variable in variables:
          variable.configure(fg=fontColour)
     ServiceModeTables.tableStatusDropDown.configure(fg=fontColour, activeforeground=fontColour)
     ServiceModeTables.tableStatusDropDown['menu'].configure(fg=fontColour, activeforeground=fontColour)
          # Changes the font colour on the customisation mode screen
     variables = [w for w in customisationPasswordScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(fg=fontColour)  
  except: # If the given parameter isn't valid (i.e. invalid hex code), this code will run instead
          customFontColourSubLabel.configure(text="Invalid code. Try again (Don't forget the # at the start!)")


# Creates an entry box to allow the user to input their own hex colour code for the font colour
customFontColour = StringVar() 
customFontColourInputBox = Entry(textConfigScreen, textvariable=customFontColour, bg=BackEnd.backgroundColour2, font=('Helvetica', BackEnd.fontSize)
                                 , borderwidth=3, relief='solid')
customFontColourInputBox.place(relx=0.7, rely=0.25, anchor='center') # Places the input box

# Creates a button for the entry box 
setCustomFontColourButton = Button(textConfigScreen, text='Set', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                                   font=('Helvetica', BackEnd.fontSize-10), command=lambda: customiseFontColour(customFontColour.get())
                                   , borderwidth=3, relief='solid')
setCustomFontColourButton.place(relx=0.65, rely=0.35, anchor='center') # Places the button

# Creates a label for the entry box
customFontColourLabel = Label(textConfigScreen, text='Custom Font Colour', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour1,
                              font=('Helvetica', BackEnd.fontSize))
customFontColourLabel.place(relx=0.7, rely=0.05, anchor='center') # Places the label
     # Creates a sub label (aka subheading)
customFontColourSubLabel = Label(textConfigScreen, text="Enter a colour code (Don't forget the # at the start!)",
                                 fg=BackEnd.fontColour, bg=BackEnd.backgroundColour1, font=('Helvetica', BackEnd.fontSize-17, 'bold'))
customFontColourSubLabel.place(relx=0.7, rely=0.15, anchor='center') # Places the sub label

# Creates a delete button for the entry box
     # Creates the delete function:
def deleteCustomFontColour():
      customFontColourInputBox.delete(0, END)
deleteCustomFontColourButton = Button(textConfigScreen, text='Delete', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                                      font=('Helvetica', BackEnd.fontSize-10), command=deleteCustomFontColour, borderwidth=3, relief='solid')
deleteCustomFontColourButton.place(relx=0.75, rely=0.35, anchor='center') # Places the button
