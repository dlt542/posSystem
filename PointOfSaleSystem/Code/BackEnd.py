# Restaurant Point-Of-Sale Back end

# Imports libraries and modules
import sqlite3
from tkinter import *
from tkinter import ttk
import os
import BackEnd
import random
import subprocess
import sys
import time

# Imports the Pillow library needed to load the background images on the interface
try:
    from PIL import Image, ImageTk  # Try to import PIL (Pillow)
except ImportError: # If there is an error (i.e. the library ins't downloaded), run the code below instead:
    print("Pillow is not installed. Installing now...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "Pillow"])
    print("Pillow installed successfully") # Indicates in the panel that the library has been installed successfully
    from PIL import Image, ImageTk  # Import PIL (Pillow)

# Imports ctypes module to improve the appearance of the GUI on high-DPI displays on Windows
try:
    from ctypes import windll
    windll.shcore.SetProcessDpiAwareness(1)
except:
    pass  # Ignore errors on non-Windows systems

# Creates an interface
root = Tk()
root.title('Restaurant Point of Sale')
root.attributes('-fullscreen', True)
# Specify minimum grid row and column sizes for a grid of given dimensions.
height, width = 250, 250
for column in range(width):
    root.columnconfigure(column, weight=1)
for row in range(height):
    root.rowconfigure(row, weight=1)

# Background images to be randomly selected from:
mainScreenImages = ['POS_IMG_1.jpg', 'POS_IMG_2.jpg', 'POS_IMG_3.jpg', 'POS_IMG_4.jpg', 'POS_IMG_5.jpg', 'POS_IMG_6.jpg',
                    'POS_IMG_7.jpg','POS_IMG_8.jpg','POS_IMG_9.jpg', 'POS_IMG_10.jpg', 'POS_IMG_11.jpg', 'POS_IMG_12.jpg']
# Get screen width and height
screenWidth = root.winfo_screenwidth()
screenHeight = root.winfo_screenheight()
# Get the absolute path of the script containing the background images
script_dir = os.path.dirname(os.path.abspath(__file__))  
backgroundImage1 = None # A variable that stores the name of the randomly selected photo for the account menu screen
backgroundImage2 = None # A variable that stores the name of the randomly selected photo for the functions menu screen 

# Sets the settings
fontColour = 'Black'
fontSize = 30
backgroundColour1 = '#868683'
backgroundColour2 = '#dcc894'

# Creates frame (pages) for the interface:
    # Software Functions:
softwareFunctionsMenu = Frame(root, bg=backgroundColour1)
accountMainMenu = Frame(root, bg=backgroundColour1)
logInScreen = Frame(root, bg=backgroundColour1)
signUpScreen = Frame(root, bg=backgroundColour1)
serviceModeScreen = Frame(root, bg=backgroundColour1)
serviceModeTablesScreen = Frame(root, bg=backgroundColour1)
customisationPasswordScreen = Frame(root, bg=backgroundColour1)
customisationMainMenuScreen = Frame(root, bg=backgroundColour1)
customiseMenuScreen = Frame(root, bg=backgroundColour1)
customiseTablesScreen = Frame(root, bg=backgroundColour1)
    # Settings:
settingsMainMenu = Frame(root, bg=backgroundColour1)
textConfigScreen = Frame(root, bg=backgroundColour1)
screenConfigScreen = Frame(root, bg=backgroundColour1)
accountSettingsScreen = Frame(root, bg=backgroundColour1)
accountSettingsPasswordScreen = Frame(root, bg=backgroundColour1)

# Creates a variable that keeps track of what account (userID) is currently signed in (-1 means no account is signed in)
currentUserID = -1
# Sets the current screen as the main menu
currentScreen = accountMainMenu

# Creates a database if the user doesn't already have one
conn = sqlite3.connect("NEAaccountDatabase.db")
    # Creates an account database (userID is the primary key)
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS Accounts ( userID INTEGER PRIMARY KEY AUTOINCREMENT, 
                  email MEDIUMTEXT, firstname TINYTEXT, surname TINYTEXT, 
                  password MEDIUMTEXT)''')
    # Creates a database of saved items
cursor.execute('''CREATE TABLE IF NOT EXISTS Items ( itemID INTEGER PRIMARY KEY AUTOINCREMENT,
               userID INTEGER, price FLOAT, itemName VARCHAR(22),
               FOREIGN KEY (userID) REFERENCES Accounts (userID))''')
    # Creates a database of saved categories
cursor.execute('''CREATE TABLE IF NOT EXISTS Categories ( categoryID INTEGER PRIMARY KEY AUTOINCREMENT, 
                    userID INTEGER,
                    categoryName VARCHAR(22) NOT NULL,
               FOREIGN KEY (userID) REFERENCES Accounts (userID))''')
    # Creates a database for CategoryItems
cursor.execute('''CREATE TABLE IF NOT EXISTS CategoryItem (categoryItemID INTEGER PRIMARY KEY AUTOINCREMENT,
               userID INTEGER, itemID INTEGER, category1 INTEGER, category2 INTEGER, category3 INTEGER,
               FOREIGN KEY (userID) REFERENCES Accounts (userID),
               FOREIGN KEY (itemID) REFERENCES Items (itemID),
               FOREIGN KEY (category1) REFERENCES Categories (categoryID),
               FOREIGN KEY (category2) REFERENCES Categories (categoryID),
               FOREIGN KEY (category3) REFERENCES Categories (categoryID))''')
    # Creates a database of saved settings (i.e. the text and screen configuration options chosen by the user)
cursor.execute('''CREATE TABLE IF NOT EXISTS Settings (settingsID INTEGER PRIMARY KEY, 
               userID INTEGER, fontColour TINYTEXT, fontSize INTEGER, screenMagnification INTEGER,
               backgroundColour1 TINYTEXT, backgroundColour2 TINYTEXT,
               FOREIGN KEY (userID) REFERENCES Accounts (userID))''')
    # Creates a database of saved tables
cursor.execute('''CREATE TABLE IF NOT EXISTS Tables ( tableNO INTEGER PRIMARY KEY AUTOINCREMENT,
               userID INTEGER, seats INTEGER, booked BOOLEAN, available BOOLEAN,
               FOREIGN KEY (userID) REFERENCES Accounts (userID))''')
    # Creates a database of saved orders
cursor.execute('''CREATE TABLE IF NOT EXISTS Orders ( orderNO INTEGER PRIMARY KEY AUTOINCREMENT,
               userID INTEGER, price FLOAT, orderTIME TIMESTAMP, customerName TINYTEXT, customerEmail TINYTEXT,
               FOREIGN KEY (userID) REFERENCES Accounts (userID))''')
conn.commit()
conn.close()

# Creates a function that sets default settings for an account that is newly made
def setDefaultSettings(userID):
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute('''SELECT userID FROM Accounts WHERE email=(?)''', (userID)) # First, gets the user ID of the account that just logged in
    cursor.execute('''UPDATE Settings SET backgroundColour1 = '#FFFFFF',
                   backgroundColour2 = '#e5e5e5', fontColour = '#000000', fontSize = 30''') # Sets the default settings
    conn.commit()
    conn.close()

# Creates a function that allows the user to exit a page to access the previous screen
def exitPageFunc(previous,current):
    current.pack_forget() # Hides current screen
    previous.pack(fill=BOTH, expand=True) # Loads previous screen
    previous.focus_set() # Sets focus on previous screen

# Creates a function that configures the application's settings based on the user's saved settings
def setSavedSettings(currentUserID):
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute('''SELECT fontColour, fontSize, backgroundColour1, backgroundColour2 FROM Settings WHERE userID=(?)''', (currentUserID,))
    settings = cursor.fetchall() # Uses a local variable to temporarily store the settings
    BackEnd.fontColour = settings[0][0]
    BackEnd.fontSize = settings[0][1]
    BackEnd.backgroundColour1 = settings[0][2]
    BackEnd.backgroundColour2 = settings[0][3]
    conn.commit()
    conn.close()

# Defines the function that loads the settings options screen
def settingsFunc():
    # Hides the current displayed frame (page):
    BackEnd.currentScreen.pack_forget()
    screenConfigScreen.pack_forget()
    textConfigScreen.pack_forget()
    accountSettingsScreen.pack_forget()
    # Loads the settings screen
    settingsMainMenu.pack(fill=BOTH, expand=True)
    settingsMainMenu.focus_set() # Sets focus to the settings screen

settingsButton = Button(root, text='⚙️', command=settingsFunc, font=('Helvetica',BackEnd.fontSize), 
                        bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour)
settingsButton.place(relx=0.96,rely=0.945,anchor='center') # Places the settings button