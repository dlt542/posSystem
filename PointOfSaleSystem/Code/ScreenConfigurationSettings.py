# MODULE 2.1 SCREEN CONFIGURATION

# Imports code from other files
import TextConfigurationSettings
import ServiceMode
import ServiceModeTables
import BackEnd
from BackEnd import *

# Creates a label for the two collections of background coolours
BackgroundColour1BoxLabel = Label(screenConfigScreen, text='Background colour', font=('Helvetica', BackEnd.fontSize), bg=BackEnd.backgroundColour1, 
                     fg=BackEnd.fontColour)
BackgroundColour1BoxLabel.place(relx=0.09,rely=0.05,anchor='w') # Places the label
BackgroundColour2BoxLabel = Label(screenConfigScreen, text='Button / Table colour', font=('Helvetica', BackEnd.fontSize), bg=BackEnd.backgroundColour1, 
                     fg=BackEnd.fontColour)
BackgroundColour2BoxLabel.place(relx=0.09, rely=0.35, anchor='w') # Places the label

# Creates a function that changes the background colour of every frame
def changeBackgroundColour1(backgroundColour1, button, tickColour):
     BackEnd.backgroundColour1 = backgroundColour1
          # Changes the background colour of the screen configuration screen
     screenConfigScreen.configure(bg=backgroundColour1)
     variables = [w for w in screenConfigScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour1)
     # --------------------------------------------------------------------------------
     # Changes the tick colour on the buttons to indicate which colour has been selected:
     whiteScreenButton.configure(fg=whiteScreenButton.cget("bg"))
     blackScreenButton.configure(fg=blackScreenButton.cget("bg"))
     redScreenButton.configure(fg=redScreenButton.cget("bg"))
     blueScreenButton.configure(fg=blueScreenButton.cget("bg"))
     greenScreenButton.configure(fg=greenScreenButton.cget("bg"))
     grayScreenButton.configure(fg=grayScreenButton.cget("bg"))
     yellowScreenButton.configure(fg=yellowScreenButton.cget("bg"))
     orangeScreenButton.configure(fg=orangeScreenButton.cget("bg"))
     purpleScreenButton.configure(fg=purpleScreenButton.cget("bg"))
     creamScreenButton.configure(fg=creamScreenButton.cget("bg"))
     brownScreenButton.configure(fg=brownScreenButton.cget("bg"))
     pinkScreenButton.configure(fg=pinkScreenButton.cget("bg"))
     button.configure(fg=tickColour)
     # ---------------------------------------------------------------------------------
          # Changes the background colour of the text configuration screen
     textConfigScreen.configure(bg=backgroundColour1)
     TextConfigurationSettings.fontSizeScale.configure(bg=backgroundColour1)
     variables = [w for w in textConfigScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour1)
          # Changes the background colour of the sign up screen
     signUpScreen.configure(bg=backgroundColour1)
     variables = [w for w in signUpScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour1)
          # Changes the background colour of the log in screen
     logInScreen.configure(bg=backgroundColour1)
     variables = [w for w in logInScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour1)
          # Changes the background colour of the account main menu screen
     accountMainMenu.configure(bg=backgroundColour1)
     variables = [w for w in accountMainMenu.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour1)
          # Changes the background colour of settings main menu screen
     settingsMainMenu.configure(bg=backgroundColour1)
     variables = [w for w in settingsMainMenu.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour1)
          # Changes the background colour of the functions main menu screen
     softwareFunctionsMenu.configure(bg=backgroundColour1)
     variables = [w for w in softwareFunctionsMenu.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour1)
          # Changes the background colour of the account settings screen
     accountSettingsPasswordScreen.configure(bg=backgroundColour1)
     variables = [w for w in accountSettingsPasswordScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour1)
     accountSettingsScreen.configure(bg=backgroundColour1)
     variables = [w for w in accountSettingsScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour1)
          # Changes the background colour of the service mode screen
     ServiceMode.categoryTable.tag_configure('selectedRow', background=backgroundColour1)
               # Clears category and item table first:
     for item in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(item)
     for item in ServiceMode.categoryTable.get_children():
          ServiceMode.categoryTable.item(item, tags='unselectedRow')
     # -------------------------------------------------------------
     ServiceMode.style.map('Treeview', background=[('selected', BackEnd.backgroundColour2)])
     ServiceMode.orderTableStyle.map('orderTableStyle.Treeview', background=[('selected', backgroundColour1)])
     ServiceMode.style.configure("Vertical.TScrollbar",
                troughcolor=backgroundColour1)
     ServiceMode.selectedCategories = []
     serviceModeScreen.configure(bg=backgroundColour1)
     variables = [w for w in serviceModeScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=BackEnd.backgroundColour2)
          # Changes the background colour of the service mode tables screen
     BackEnd.serviceModeTablesScreen.configure(bg=backgroundColour1)
     ServiceModeTables.tablesStyle.map('tableStyle.Treeview',  background=[('selected', backgroundColour1)], foreground=[('selected', BackEnd.fontColour)])
     ServiceModeTables.tableStatusDropDown.configure(bg=backgroundColour1, activebackground=backgroundColour1)
     ServiceModeTables.tableStatusDropDown['menu'].configure(bg=backgroundColour1, activebackground=backgroundColour1)
          # Changes the background colour of the customisation mode screens
     BackEnd.customisationPasswordScreen.configure(bg=backgroundColour1)
     variables = [w for w in customisationPasswordScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour1)

# Creates a function that changes the background colour of button, table, input boxes
def changeBackgroundColour2(backgroundColour2, button, tickColour):
     BackEnd.backgroundColour2 = backgroundColour2
          # Changes the button colours on the root window
     variables = [w for w in root.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the screen configuration screen
     variables = [w for w in screenConfigScreen.winfo_children() if isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the font colour on the service mode tables screen
     ServiceModeTables.tablesStyle.configure("tableStyle.Treeview", background=backgroundColour2)
     ServiceModeTables.tablesStyle.configure("tableStyle.Treeview.Heading", background=backgroundColour2)
     # --------------------------------------------------------------------------------
     # Changes the tick colour on the buttons to indicate which colour has been selected:
     whiteVariablesButton.configure(fg=whiteVariablesButton.cget("bg"))
     blackVariablesButton.configure(fg=blackVariablesButton.cget("bg"))
     redVariablesButton.configure(fg=redVariablesButton.cget("bg"))
     blueVariablesButton.configure(fg=blueVariablesButton.cget("bg"))
     greenVariablesButton.configure(fg=greenVariablesButton.cget("bg"))
     grayVariablesButton.configure(fg=grayVariablesButton.cget("bg"))
     yellowVariablesButton.configure(fg=yellowVariablesButton.cget("bg"))
     orangeVariablesButton.configure(fg=orangeVariablesButton.cget("bg"))
     purpleVariablesButton.configure(fg=purpleVariablesButton.cget("bg"))
     creamVariablesButton.configure(fg=creamVariablesButton.cget("bg"))
     brownVariablesButton.configure(fg=brownVariablesButton.cget("bg"))
     pinkVariablesButton.configure(fg=pinkVariablesButton.cget("bg"))
     button.configure(fg=tickColour)
     # ---------------------------------------------------------------------------------
     setCustomBackgroundColourButton.configure(bg=backgroundColour2)
     setCustomVariablesColourButton.configure(bg=backgroundColour2)
     deleteCustomVariablesColourButton.configure(bg=backgroundColour2)
     deleteCustomBackgroundColourButton.configure(bg=backgroundColour2)
          # Changes the background colour of the text configuration screen
     TextConfigurationSettings.fontSizeScale.configure(troughcolor=backgroundColour2)
     TextConfigurationSettings.setFontSizeButton.configure(bg=backgroundColour2)
     TextConfigurationSettings.resetFontSizeButton.configure(bg=backgroundColour2)
     TextConfigurationSettings.setCustomFontColourButton.configure(bg=backgroundColour2)
     TextConfigurationSettings.customFontColourInputBox.configure(bg=backgroundColour2)
     TextConfigurationSettings.deleteCustomFontColourButton.configure(bg=backgroundColour2)
          # Changes the background colour of the sign up screen
     variables = [w for w in signUpScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the log in screen
     variables = [w for w in logInScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the account main menu screen
     variables = [w for w in accountMainMenu.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of settings main menu screen
     variables = [w for w in settingsMainMenu.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the functions main menu screen
     variables = [w for w in softwareFunctionsMenu.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the account settings screen
     variables = [w for w in accountSettingsPasswordScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
     variables = [w for w in accountSettingsScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the service mode screen
     ServiceMode.categoryTable.tag_configure('unselectedRow', background=backgroundColour2)
     # Clears category and item table first:
     for item in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(item)
     for item in ServiceMode.categoryTable.get_children():
          ServiceMode.categoryTable.item(item, tags='unselectedRow')
     # -------------------------------------------------------------
     ServiceMode.style.map('Treeview', background=[('selected', BackEnd.backgroundColour2)])
     ServiceMode.selectedCategories = []
     variables = [w for w in serviceModeScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry) or isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
     ServiceMode.style.configure("Treeview", 
                fieldbackground=backgroundColour2,
                background=backgroundColour2)
     ServiceMode.style.configure('Treeview.Heading',
                background=backgroundColour2)
     ServiceMode.style.map('itemTableStyle.Treeview', background=[('selected', backgroundColour1)])
     ServiceMode.style.configure('itemTableStyle.Treeview', background=backgroundColour2, 
                                 fieldbackground=backgroundColour2)
     ServiceMode.style.configure("Vertical.TScrollbar",  
                background=backgroundColour2) 
     ServiceMode.orderTableStyle.configure("orderTableStyle.Treeview", 
                fieldbackground=backgroundColour2,
                background=backgroundColour2)
     ServiceMode.orderTableStyle.configure('orderTableStyle.Treeview.Heading',
                background=backgroundColour2)
          # Changes the background colour on the service mode tables screen
     ServiceModeTables.tablesStyle.configure("tableStyle.Treeview", background=backgroundColour2, fieldbackground=backgroundColour2)
     ServiceModeTables.tablesStyle.configure("tableStyle.Treeview.Heading", background=backgroundColour2)
     variables = [w for w in serviceModeTablesScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
     ServiceModeTables.tableStatusCanvas.configure(bg=backgroundColour2)
     variables = [w for w in ServiceModeTables.tableStatusCanvas.winfo_children() if isinstance(w, Label) or isinstance(w, Button)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
     ServiceModeTables.tableStatusDropDown.configure(activebackground=backgroundColour2)
     ServiceModeTables.tableStatusDropDown['menu'].configure(activebackground=backgroundColour2)
          # Changes the background colour on the customisation mode screen
     variables = [w for w in customisationPasswordScreen.winfo_children() if isinstance(w, Entry) or isinstance(w, Button)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)

     # Creates preset colour buttons ,that the user can choose from, to change the screen background colour:
whiteScreenButton = Button(screenConfigScreen, text='✔️', bg='White', fg='White', command=lambda: changeBackgroundColour1('White', whiteScreenButton, 'Black'), borderwidth=3, relief='solid')
whiteScreenButton.place(relx=0.11, rely=0.2, anchor='center') # Places the button
blackScreenButton = Button(screenConfigScreen, text='✔️', bg='Black', fg='Black', command=lambda: changeBackgroundColour1('Black', blackScreenButton, 'White'), borderwidth=3, relief='solid')
blackScreenButton.place(relx=0.11, rely=0.25, anchor='center') # Places the button
redScreenButton = Button(screenConfigScreen, text='✔️', bg='#df3439', fg='#df3439', command=lambda: changeBackgroundColour1('#df3439', redScreenButton, 'Black'), borderwidth=3, relief='solid')
redScreenButton.place(relx=0.15,rely=0.2,anchor='center') # Places the button
blueScreenButton = Button(screenConfigScreen,text='✔️', bg='#2c586e', fg='#2c586e', command=lambda: changeBackgroundColour1('#2c586e', blueScreenButton, 'Black'), borderwidth=3, relief='solid')
blueScreenButton.place(relx=0.19, rely=0.2, anchor='center') # Places the button
greenScreenButton = Button(screenConfigScreen, text='✔️', bg='#8c9c7c', fg='#8c9c7c', command=lambda: changeBackgroundColour1('#8c9c7c', greenScreenButton, 'Black'), borderwidth=3, relief='solid')
greenScreenButton.place(relx=0.23, rely=0.2, anchor='center') # Places the button
grayScreenButton = Button(screenConfigScreen, text='✔️', bg='#868683', fg='Black', command=lambda: changeBackgroundColour1('#868683', grayScreenButton, 'Black'), borderwidth=3, relief='solid')
grayScreenButton.place(relx=0.27, rely=0.2, anchor='center') # Places the button
yellowScreenButton = Button(screenConfigScreen, text='✔️', bg='#f5dd29', fg='#f5dd29', command=lambda: changeBackgroundColour1('#f5dd29', yellowScreenButton, 'Black'), borderwidth=3, relief='solid')
yellowScreenButton.place(relx=0.31, rely=0.2, anchor='center') # Places the button
orangeScreenButton = Button(screenConfigScreen, text='✔️', bg='#EE7E01', fg='#EE7E01', command=lambda: changeBackgroundColour1('#EE7E01', orangeScreenButton, 'Black'), borderwidth=3, relief='solid')
orangeScreenButton.place(relx=0.15, rely=0.25, anchor='center') # Places the button
purpleScreenButton = Button(screenConfigScreen, text='✔️', bg='#ab47bc', fg='#ab47bc', command=lambda: changeBackgroundColour1('#ab47bc', purpleScreenButton, 'Black'), borderwidth=3, relief='solid')
purpleScreenButton.place(relx=0.19, rely=0.25, anchor='center') # Places the button
creamScreenButton = Button(screenConfigScreen, text='✔️', bg='#FFFDD0', fg='#FFFDD0', command=lambda: changeBackgroundColour1('#FFFDD0', creamScreenButton, 'Black'), borderwidth=3, relief='solid')
creamScreenButton.place(relx=0.23, rely=0.25, anchor='center') # Places the button
brownScreenButton = Button(screenConfigScreen, text='✔️', bg='#5a382f', fg='#5a382f', command=lambda: changeBackgroundColour1('#5a382f', brownScreenButton, 'Black'), borderwidth=3, relief='solid')
brownScreenButton.place(relx=0.27, rely=0.25, anchor='center') # Places the button
pinkScreenButton = Button(screenConfigScreen, text='✔️', bg='#ffafcc', fg='#ffafcc', command=lambda: changeBackgroundColour1('#ffafcc', pinkScreenButton, 'Black'), borderwidth=3, relief='solid')
pinkScreenButton.place(relx=0.31, rely=0.25, anchor='center') # Places te button


     # Creates preset colour buttons, that the user can choose from, to change the background colour of buttons, entry boxes and tables:
whiteVariablesButton = Button(screenConfigScreen, text='✔️', bg='#e5e5e5', fg='#e5e5e5', command=lambda: changeBackgroundColour2('#e5e5e5', whiteVariablesButton, 'Black'), borderwidth=3, relief='solid')
whiteVariablesButton.place(relx=0.11, rely=0.5, anchor='center') # Places the button
blackVariablesButton = Button(screenConfigScreen, text='✔️', bg='#595959', fg='#595959', command=lambda: changeBackgroundColour2('#595959', blackVariablesButton, 'White'), borderwidth=3, relief='solid')
blackVariablesButton.place(relx=0.11, rely=0.55, anchor='center') # Places the button
redVariablesButton = Button(screenConfigScreen, text='✔️', bg='#e87a6b', fg='#e87a6b', command=lambda: changeBackgroundColour2('#e87a6b', redVariablesButton, 'Black'), borderwidth=3, relief='solid')
redVariablesButton.place(relx=0.15,rely=0.5,anchor='center') # Places the button
blueVariablesButton = Button(screenConfigScreen,text='✔️', bg='#4E80AB', fg='#4E80AB', command=lambda: changeBackgroundColour2('#4E80AB', blueVariablesButton, 'Black'), borderwidth=3, relief='solid')
blueVariablesButton.place(relx=0.19, rely=0.5, anchor='center') # Places the button
greenVariablesButton = Button(screenConfigScreen, text='✔️', bg='#c0cca4', fg='#c0cca4', command=lambda: changeBackgroundColour2('#c0cca4', greenVariablesButton, 'Black'), borderwidth=3, relief='solid')
greenVariablesButton.place(relx=0.23, rely=0.5, anchor='center') # Places the button
grayVariablesButton = Button(screenConfigScreen, text='✔️', bg='White', fg='White', command=lambda: changeBackgroundColour2('White', grayVariablesButton, 'Black'), borderwidth=3, relief='solid')
grayVariablesButton.place(relx=0.27, rely=0.5, anchor='center') # Places the button
yellowVariablesButton = Button(screenConfigScreen, text='✔️', bg='#f3e260', fg='#f3e260', command=lambda: changeBackgroundColour2('#f3e260', yellowVariablesButton, 'Black'), borderwidth=3, relief='solid')
yellowVariablesButton.place(relx=0.31, rely=0.5, anchor='center') # Places the button
orangeVariablesButton = Button(screenConfigScreen, text='✔️', bg='#FFB055', fg='#FFB055', command=lambda: changeBackgroundColour2('#FFB055', orangeVariablesButton, 'Black'), borderwidth=3, relief='solid')
orangeVariablesButton.place(relx=0.15, rely=0.55, anchor='center') # Places the button
purpleVariablesButton = Button(screenConfigScreen, text='✔️', bg='#E5CDFB', fg='#E5CDFB', command=lambda: changeBackgroundColour2('#E5CDFB', purpleVariablesButton, 'Black'), borderwidth=3, relief='solid')
purpleVariablesButton.place(relx=0.19, rely=0.55, anchor='center') # Places the button
creamVariablesButton = Button(screenConfigScreen, text='✔️', bg='#FEF5E2', fg='#FEF5E2', command=lambda: changeBackgroundColour2('#FEF5E2', creamVariablesButton, 'Black'), borderwidth=3, relief='solid')
creamVariablesButton.place(relx=0.23, rely=0.55, anchor='center') # Places the button
brownVariablesButton = Button(screenConfigScreen, text='✔️', bg='#dcc894', fg='Black', command=lambda: changeBackgroundColour2('#dcc894', brownVariablesButton, 'Black'), borderwidth=3, relief='solid')
brownVariablesButton.place(relx=0.27, rely=0.55, anchor='center') # Places the button
pinkVariablesButton = Button(screenConfigScreen, text='✔️', bg='#FFE1F4', fg='#FFE1F4', command=lambda: changeBackgroundColour2('#FFE1F4', pinkVariablesButton, 'Black'), borderwidth=3, relief='solid')
pinkVariablesButton.place(relx=0.31, rely=0.55, anchor='center') # Places te button

# ----------------------------------------------------------------------------------------------------------

# Creates a function to allow the user to customise the font colour with a specific hex code of their choice
def customiseBackgroundColour(backgroundColour):
 if len(customBackgroundColour.get()) > 0:
  try: # The 'Try' statement tests if the code will run successfully with the given parameter
     BackEnd.backgroundColour1 = backgroundColour
     customBackgroundColourSubLabel.configure(text="Colour successfully applied!")
          # Changes the background colour on the text configuration screen
     textConfigScreen.configure(bg=backgroundColour)
     variables = [w for w in textConfigScreen.winfo_children() if isinstance(w, Scale) or isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour)
          # Changes the background colour on the root window
     root.configure(bg=backgroundColour)
     variables = [w for w in root.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour)
          # Changes the background colour on the functions main menu
     softwareFunctionsMenu.configure(bg=backgroundColour)
     variables = [w for w in softwareFunctionsMenu.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour)
          # Changes the background colour on the settings main menu
     settingsMainMenu.configure(bg=backgroundColour)
     variables = [w for w in settingsMainMenu.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour)
          # Changes the background colour on the log in screen
     logInScreen.configure(bg=backgroundColour)
     variables = [w for w in logInScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour)
          # Changes the background colour on the sign up screen
     signUpScreen.configure(bg=backgroundColour)
     variables = [w for w in signUpScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour)
          # Changes the background colour on the account main menu screen
     accountMainMenu.configure(bg=backgroundColour)
     variables = [w for w in accountMainMenu.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour)
          # Changes the background colour on the screen configuration screen
     screenConfigScreen.configure(bg=backgroundColour)
     variables = [w for w in screenConfigScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour)
          # Changes the background colour of the account settings screen
     accountSettingsPasswordScreen.configure(bg=backgroundColour)
     variables = [w for w in accountSettingsPasswordScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour)
     accountSettingsScreen.configure(bg=backgroundColour)
     variables = [w for w in accountSettingsScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour)
          # Changes the background colour of the service mode screen
     ServiceMode.categoryTable.tag_configure('selectedRow', background=backgroundColour)
           # Clears category and item table first:
     for item in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(item)
     for item in ServiceMode.categoryTable.get_children():
          ServiceMode.categoryTable.item(item, tags='unselectedRow')
     # -------------------------------------------------------------
     ServiceMode.style.map('Treeview', background=[('selected', BackEnd.backgroundColour2)])
     ServiceMode.orderTableStyle.map('orderTableStyle.Treeview', background=[('selected', backgroundColour)])
     ServiceMode.style.configure("Vertical.TScrollbar",
                troughcolor=backgroundColour)
     ServiceMode.selectedCategories = []
     serviceModeScreen.configure(bg=backgroundColour)
     variables = [w for w in serviceModeScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=BackEnd.backgroundColour2)
          # Changes the background colour on the service mode tables screen
     BackEnd.serviceModeTablesScreen.configure(bg=backgroundColour)
     ServiceModeTables.tablesStyle.map('tableStyle.Treeview',  background=[('selected', backgroundColour)], foreground=[('selected', BackEnd.fontColour)])
     ServiceModeTables.tableStatusDropDown.configure(bg=backgroundColour)
     ServiceModeTables.tableStatusDropDown['menu'].configure(bg=backgroundColour, activebackground=backgroundColour)
          # Changes the background colour of the customisation mode screens
     BackEnd.customisationPasswordScreen.configure(bg=backgroundColour)
     variables = [w for w in customisationPasswordScreen.winfo_children() if isinstance(w, Label)]
     for variable in variables:
          variable.configure(bg=backgroundColour)
          # --------------------------------------------------------------------------------
     # Changes the tick colour on the buttons to indicate which colour has been selected:
     whiteScreenButton.configure(fg=whiteScreenButton.cget("bg"))
     blackScreenButton.configure(fg=blackScreenButton.cget("bg"))
     redScreenButton.configure(fg=redScreenButton.cget("bg"))
     blueScreenButton.configure(fg=blueScreenButton.cget("bg"))
     greenScreenButton.configure(fg=greenScreenButton.cget("bg"))
     grayScreenButton.configure(fg=grayScreenButton.cget("bg"))
     yellowScreenButton.configure(fg=yellowScreenButton.cget("bg"))
     orangeScreenButton.configure(fg=orangeScreenButton.cget("bg"))
     purpleScreenButton.configure(fg=purpleScreenButton.cget("bg"))
     creamScreenButton.configure(fg=creamScreenButton.cget("bg"))
     brownScreenButton.configure(fg=brownScreenButton.cget("bg"))
     pinkScreenButton.configure(fg=pinkScreenButton.cget("bg"))
     # ---------------------------------------------------------------------------------
  except: # If the given parameter isn't valid (i.e. invalid hex code), this code will run instead
          customBackgroundColourSubLabel.configure(text="Invalid code. Try again (Don't forget the # at the start!)")

# Creates an entry box to allow the user to input their own hex colour code for the font colour
customBackgroundColour = StringVar() 
customBackgroundColourInputBox = Entry(screenConfigScreen, textvariable=customBackgroundColour, bg=BackEnd.backgroundColour2, font=('Helvetica', BackEnd.fontSize)
                                       , borderwidth=3, relief='solid')
customBackgroundColourInputBox.place(relx=0.7, rely=0.25, anchor='center') # Places the input box

# Creates a button for the entry box 
setCustomBackgroundColourButton = Button(screenConfigScreen, text='Set', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                                   font=('Helvetica', BackEnd.fontSize-10), command=lambda: customiseBackgroundColour(customBackgroundColour.get())
                                   , borderwidth=3, relief='solid')
setCustomBackgroundColourButton.place(relx=0.65, rely=0.35, anchor='center') # Places the button

# Creates a label for the entry box
customBackgroundColourLabel = Label(screenConfigScreen, text='Custom Background Colour', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour1,
                              font=('Helvetica', BackEnd.fontSize))
customBackgroundColourLabel.place(relx=0.7, rely=0.05, anchor='center') # Places the label
     # Creates a sub label (aka subheading)
customBackgroundColourSubLabel = Label(screenConfigScreen, text="Enter a colour code (Don't forget the # at the start!)",
                                 fg=BackEnd.fontColour, bg=BackEnd.backgroundColour1, font=('Helvetica', BackEnd.fontSize-17, 'bold'))
customBackgroundColourSubLabel.place(relx=0.7, rely=0.15, anchor='center') # Places the sub label

# Creates a delete button for the entry box
     # Creates the delete function:
def deleteCustomBackgroundColour():
      customBackgroundColourInputBox.delete(0, END)
deleteCustomBackgroundColourButton = Button(screenConfigScreen, text='Delete', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                                      font=('Helvetica', BackEnd.fontSize-10), command=deleteCustomBackgroundColour, borderwidth=3, relief='solid')
deleteCustomBackgroundColourButton.place(relx=0.75, rely=0.35, anchor='center') # Places the button

# ----------------------------------------------------------------------------------------------------------

# Creates a function to allow the user to customise the button / table colours with a specific hex code of their choice
def customiseVariablesColour(backgroundColour2):
 if len(customVariablesColour.get()) > 0:
  try: # The 'Try' statement tests if the code will run successfully with the given parameter
     BackEnd.backgroundColour2 = backgroundColour2
     customVariablesColourSubLabel.configure(text="Colour successfully applied!")
          # Changes the button colours on the root window
     variables = [w for w in root.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the screen configuration screen
     variables = [w for w in screenConfigScreen.winfo_children() if isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
     # --------------------------------------------------------------------------------
     # Changes the tick colour on the buttons to indicate which colour has been selected:
     whiteVariablesButton.configure(fg=whiteVariablesButton.cget("bg"))
     blackVariablesButton.configure(fg=blackVariablesButton.cget("bg"))
     redVariablesButton.configure(fg=redVariablesButton.cget("bg"))
     blueVariablesButton.configure(fg=blueVariablesButton.cget("bg"))
     greenVariablesButton.configure(fg=greenVariablesButton.cget("bg"))
     grayVariablesButton.configure(fg=grayVariablesButton.cget("bg"))
     yellowVariablesButton.configure(fg=yellowVariablesButton.cget("bg"))
     orangeVariablesButton.configure(fg=orangeVariablesButton.cget("bg"))
     purpleVariablesButton.configure(fg=purpleVariablesButton.cget("bg"))
     creamVariablesButton.configure(fg=creamVariablesButton.cget("bg"))
     brownVariablesButton.configure(fg=brownVariablesButton.cget("bg"))
     pinkVariablesButton.configure(fg=pinkVariablesButton.cget("bg"))
     # ---------------------------------------------------------------------------------
     setCustomBackgroundColourButton.configure(bg=backgroundColour2)
     setCustomVariablesColourButton.configure(bg=backgroundColour2)
     deleteCustomVariablesColourButton.configure(bg=backgroundColour2)
     deleteCustomBackgroundColourButton.configure(bg=backgroundColour2)
          # Changes the background colour of the text configuration screen
     TextConfigurationSettings.fontSizeScale.configure(troughcolor=backgroundColour2)
     TextConfigurationSettings.setFontSizeButton.configure(bg=backgroundColour2)
     TextConfigurationSettings.resetFontSizeButton.configure(bg=backgroundColour2)
     TextConfigurationSettings.setCustomFontColourButton.configure(bg=backgroundColour2)
     TextConfigurationSettings.customFontColourInputBox.configure(bg=backgroundColour2)
     TextConfigurationSettings.deleteCustomFontColourButton.configure(bg=backgroundColour2)
          # Changes the background colour of the sign up screen
     variables = [w for w in signUpScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the log in screen
     variables = [w for w in logInScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the account main menu screen
     variables = [w for w in accountMainMenu.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of settings main menu screen
     variables = [w for w in settingsMainMenu.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the functions main menu screen
     variables = [w for w in softwareFunctionsMenu.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the account settings screen
     variables = [w for w in accountSettingsPasswordScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
     variables = [w for w in accountSettingsScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
          # Changes the background colour of the service mode screen
     ServiceMode.categoryTable.tag_configure('unselectedRow', background=backgroundColour2)
           # Clears category and item table first:
     for item in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(item)
     for item in ServiceMode.categoryTable.get_children():
          ServiceMode.categoryTable.item(item, tags='unselectedRow')
     # -------------------------------------------------------------
     ServiceMode.style.map('Treeview', background=[('selected', BackEnd.backgroundColour2)])
     ServiceMode.selectedCategories = []
     variables = [w for w in serviceModeScreen.winfo_children() if isinstance(w, Button) or isinstance(w, Entry)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
     ServiceMode.style.configure("Treeview", 
                fieldbackground=backgroundColour2,
                background=backgroundColour2)
     ServiceMode.style.configure('Treeview.Heading',
                background=backgroundColour2)
     ServiceMode.style.map('itemTableStyle.Treeview', background=[('selected', backgroundColour1)], foreground=[('selected', BackEnd.fontColour)])
     ServiceMode.style.configure('itemTableStyle.Treeview', background=backgroundColour2, 
                                 fieldbackground=backgroundColour2)
     ServiceMode.style.configure("Vertical.TScrollbar",  
                background=backgroundColour2) 
     ServiceMode.orderTableStyle.configure("orderTableStyle.Treeview", 
                fieldbackground=backgroundColour2,
                background=backgroundColour2)
     ServiceMode.orderTableStyle.configure('orderTableStyle.Treeview.Heading',
                background=backgroundColour2)
          # Changes the background colour on the service mode tables screen
     ServiceModeTables.tablesStyle.configure("tableStyle.Treeview", background=backgroundColour2, fieldbackground=backgroundColour2)
     ServiceModeTables.tablesStyle.configure("tableStyle.Treeview.Heading", background=backgroundColour2)
     variables = [w for w in serviceModeTablesScreen.winfo_children() if isinstance(w, Label) or isinstance(w, Button)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
     variables = [w for w in ServiceModeTables.tableStatusCanvas.winfo_children() if isinstance(w, Label) or isinstance(w, Button)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
     ServiceModeTables.tableStatusCanvas.configure(bg=backgroundColour2)
     variables = [w for w in ServiceModeTables.tableStatusCanvas.winfo_children() if isinstance(w, Label) or isinstance(w, Button)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
     ServiceModeTables.tableStatusDropDown.configure(activebackground=backgroundColour2)
     ServiceModeTables.tableStatusDropDown['menu'].configure(activebackground=backgroundColour2)
          # Changes the background colour on the customisation mode screen
     variables = [w for w in customisationPasswordScreen.winfo_children() if isinstance(w, Entry) or isinstance(w, Button)]
     for variable in variables:
          variable.configure(bg=backgroundColour2)
  except: # If the given parameter isn't valid (i.e. invalid hex code), this code will run instead
          customVariablesColourSubLabel.configure(text="Invalid code. Try again (Don't forget the # at the start!)")

# Creates an entry box to allow the user to input their own hex colour code for the font colour
customVariablesColour = StringVar() 
customVariablesColourInputBox = Entry(screenConfigScreen, textvariable=customVariablesColour, bg=BackEnd.backgroundColour2, font=('Helvetica', BackEnd.fontSize)
                                      , borderwidth=3, relief='solid')
customVariablesColourInputBox.place(relx=0.7, rely=0.65, anchor='center') # Places the input box

# Creates a button for the entry box 
setCustomVariablesColourButton = Button(screenConfigScreen, text='Set', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                                   font=('Helvetica', BackEnd.fontSize-10), command=lambda: customiseVariablesColour(customVariablesColour.get()), borderwidth=3, relief='solid')
setCustomVariablesColourButton.place(relx=0.65, rely=0.75, anchor='center') # Places the button

# Creates a label for the entry box
customVariablesColourLabel = Label(screenConfigScreen, text='Custom Button / Table Colour', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour1,
                              font=('Helvetica', BackEnd.fontSize))
customVariablesColourLabel.place(relx=0.7, rely=0.45, anchor='center') # Places the label
     # Creates a sub label (aka subheading)
customVariablesColourSubLabel = Label(screenConfigScreen, text="Enter a colour code (Don't forget the # at the start!)",
                                 fg=BackEnd.fontColour, bg=BackEnd.backgroundColour1, font=('Helvetica', BackEnd.fontSize-17, 'bold'))
customVariablesColourSubLabel.place(relx=0.7, rely=0.55, anchor='center') # Places the sub label

# Creates a delete button for the entry box
     # Creates the delete function:
def deleteCustomVariablesColour():
      customVariablesColourInputBox.delete(0, END)
deleteCustomVariablesColourButton = Button(screenConfigScreen, text='Delete', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                                      font=('Helvetica', BackEnd.fontSize-10), command=deleteCustomVariablesColour, borderwidth=3, relief='solid')
deleteCustomVariablesColourButton.place(relx=0.75, rely=0.75, anchor='center') # Places the button