# MODULE 1.1 SERVICE MODE TABLE SERVICE 

# Imports libraries and modules
import BackEnd
from BackEnd import *
from ServiceMode import *

# Creates a style object for the treeview tables
tablesStyle = ttk.Style()
# Configure the colours of the tables
tablesStyle.theme_use('default')
    # Category Table:
tablesStyle.configure("tableStyle.Treeview", 
                fieldbackground=BackEnd.backgroundColour2,
                background=BackEnd.backgroundColour2,
                foreground=BackEnd.fontColour,
                rowheight=130,
                font=('Helvetica', BackEnd.fontSize-18)
                ,borderwidth=5, relief='solid')
tablesStyle.configure('tableStyle.Treeview.Heading',
                foreground=BackEnd.fontColour,
                background=BackEnd.backgroundColour2,
                font=('Helvetica', BackEnd.fontSize-15, 'bold'),borderwidth=5, relief='solid')
tablesStyle.map('tableStyle.Treeview', background=[('selected',BackEnd.backgroundColour1)], foreground=[('selected',BackEnd.fontColour)])

# Create all the global variables to be used within functions
allTables = [] # A global variable that keeps track of all the tables saved in the user's account
selectedTableRow = -1 # A global variable that keeps track of the currently selected table row (-1 means no row is selected)

# Creates treeview tables for the table operations 
    #  A treeview table that shows the tables that are currently available
availableTables = ttk.Treeview(serviceModeTablesScreen, columns=('tableID', 'seats'), show='headings', style='tableStyle.Treeview')
    # A treeview table that shows the tables that are currently booked
bookedTables = ttk.Treeview(serviceModeTablesScreen, columns=('tableID', 'seats'), show='headings', style='tableStyle.Treeview')
    # A treeview table that shows the tables that are currently unavailable (i.e. occupied)
unavailableTables = ttk.Treeview(serviceModeTablesScreen, columns=('tableID', 'seats'), show='headings', style='tableStyle.Treeview')

# Formates the columns of each table
    # Available tables:
availableTables.column('tableID', anchor=CENTER, width=300)
availableTables.column('seats', anchor=CENTER, width=600)
availableTables['show']=['headings']
    # Booked tables:
bookedTables.column('tableID', anchor=CENTER, width=300)
bookedTables.column('seats', anchor=CENTER, width=600)
bookedTables['show']=['headings']
    # Unavailable tables:
unavailableTables.column('tableID', anchor=CENTER, width=300)
unavailableTables.column('seats', anchor=CENTER, width=600)
unavailableTables['show']=['headings']

# Formates the headings of each tables
availableTables.heading('tableID', text='Table', anchor=W)
availableTables.heading('seats', text='No. of Seats', anchor=W)
bookedTables.heading('tableID', text='Table', anchor=W)
bookedTables.heading('seats', text='No. of Seats', anchor=W)
unavailableTables.heading('tableID', text='Table', anchor=W)
unavailableTables.heading('seats', text='No. of Seats', anchor=W)

# Places each of the treeview tables on the screen
availableTables.place(relx=0.015, rely=0.1, anchor='nw', relheight=0.75) # Places the treeview table
bookedTables.place(relx=0.27, rely=0.1, anchor='nw', relheight=0.75) # Places the treeview table
unavailableTables.place(relx=0.525, rely=0.1, anchor='nw', relheight=0.75) # Places the treeview table

# ----------------------------------------------------------------------------------------------------

# Creates a function that retrives all the tables saved in the user's account
def retrieveTables():
    global allTables
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute("""SELECT * FROM Tables WHERE userID=(?)""", (BackEnd.currentUserID,)) # Retrieves all the information about tables
    for table in cursor.fetchall():
        allTables.append([table[0], table[2], table[3], table[4]])
    conn.commit()
    conn.close()

# Creates a function that sorts the tables into their corresponding type (available, booked, unavailable)
def sortTables():
    global allTables
    # First place all the unavailable tables into the treeview table
    for array in allTables:
        if array[3] == 1: # If the unavailable status is true:
            availableTables.insert(parent='', values=(f'({allTables.index(array)+1})', array[1]), index='end') # Inserts the table
        elif array[2] == 1: # If the booked status is true:
            bookedTables.insert(parent='', values=(f'({allTables.index(array)+1})', array[1]), index='end') # Inserts the table
        else: # If the both the unavailable status and booked status are NOT true (aka. the table is not booked and is available):
            unavailableTables.insert(parent='', values=(f'({allTables.index(array)+1})', array[1]), index='end') # Inserts the table
        
# Creates a function that highlights the rows on the treeview tables
def tablesHighlightRow(table):
    global selectedTableRow
    global currentStatus
    try:
        # Ensure a row is selected
        selectedRow = table.selection()
        if not selectedRow:
            return  # Exit if no row is selected

        # Get the first selected row and its values
        selectedRow = selectedRow[0]
        selectedTableRow = (table, selectedRow) # Updates the variable that tracks the currently selected table row
        tables = [availableTables, bookedTables, unavailableTables]
        for i in tables:
            if i != table: # For every other table, deselect their rows
                for row in i.selection():
                    i.selection_remove(row)
            else: # Gets the table number and number of seats from the selected table
                canvasTableNumber.configure(text=f"Table Number:\n{table.item(selectedRow, 'values')[0]}")
                canvasSeatNumber.configure(text=f"No. of seats:\n{table.item(selectedRow, 'values')[1]}")
        # Gets the table status from the selected table 
        if table == availableTables: # If the selected row is an available table
            canvasTableStatus.configure(text=f"Table Status:\nAvailable")
            currentStatus.set('Available')
        elif table == bookedTables: # If the selected row is a booked table
            canvasTableStatus.configure(text=f"Table Status:\nBooked")
            currentStatus.set('Booked')
        else:
            canvasTableStatus.configure(text=f"Table Status:\nIn Use") # If the selected row is an unavailable table
            currentStatus.set('In Use')
        tableStatusDropDown.place_forget()
    except:
        pass
        
# Binds the highlight function
availableTables.bind('<<TreeviewSelect>>', lambda e: tablesHighlightRow(availableTables))
bookedTables.bind('<<TreeviewSelect>>', lambda e: tablesHighlightRow(bookedTables))
unavailableTables.bind('<<TreeviewSelect>>', lambda e: tablesHighlightRow(unavailableTables))
# -------------------------------------------------------------------------------------------------------------
# Creates a canvas for the box that displays the status of a table
tableStatusCanvas = Canvas(serviceModeTablesScreen, bg=BackEnd.backgroundColour2, width=770, height=2000
                           , borderwidth=3, relief='solid')
tableStatusCanvas.place(relx=0.882, rely=0.45, anchor='center') # Places the canvas on the screen

# Puts text on the canvas box:
    # Table number:
canvasTableNumber = Label(tableStatusCanvas, text='Table Number: -', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                               font=('Helvetica', BackEnd.fontSize-8))
canvasTableNumber.place(relx=0.03, rely=0.06, anchor='w') # Places the label
    # Table status:
canvasTableStatus = Label(tableStatusCanvas, text='Table Status: -', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                               font=('Helvetica', BackEnd.fontSize-8))
canvasTableStatus.place(relx=0.03, rely=0.26, anchor='w') # Places the label
    # Seat number:
canvasSeatNumber = Label(tableStatusCanvas, text='No. of seats: -', fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2,
                               font=('Helvetica', BackEnd.fontSize-8))
canvasSeatNumber.place(relx=0.03, rely=0.46, anchor='w') # Places the label
# ----------------------------------------------------------------------------------------------------------------
currentStatus = StringVar() # Creates a string variable to represent the current table status
tableStatusDropDown = OptionMenu(tableStatusCanvas, currentStatus, 'Available', 'Booked', 'In Use')
tableStatusDropDown.configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour,
                        font=('Helvetica', BackEnd.fontSize), activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
tableStatusDropDown['menu'].configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour,
                        font=('Helvetica', BackEnd.fontSize-5), activebackground=BackEnd.backgroundColour2,
                        activeforeground=BackEnd.fontColour)

# Creates a function that allows the user to update the table status
def updateTableStatusFunc():
    global selectedTableRow
    if selectedTableRow != -1: # If the selectedTableRow variable does have a row assigned to it:
        canvasTableStatus.configure(text='Table Status: ')
        tableStatusDropDown.place(relx=0.02, rely=0.33, anchor='w') # Places the drop down menu
        updateTableStatusButton.place_forget() # Hides the update status button
        saveTableStatusButton.place(relx=0.5, rely=0.8, anchor='center') # Places the button

# Creates a button that allows the user to update the table status
updateTableStatusButton = Button(tableStatusCanvas, text='Update Table', command=updateTableStatusFunc,
                                 bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-10)
                                 ,borderwidth=3, relief='solid')
updateTableStatusButton.place(relx=0.5, rely=0.8, anchor='center') # Places the button

# Creates a function that allows the user to save the changes made to the table
def saveTableStatusFunc():
    global currentStatus
    global selectedTableRow
    global allTables
    # Updates the tables:
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    if currentStatus.get() == 'Available': # Update the table status to available
        cursor.execute("""UPDATE Tables SET booked=(?), available=(?) WHERE tableNO=(?) AND userID=(?)""", 
                       (0,1,selectedTableRow[0].item(selectedTableRow[1], 'values')[0].strip('()'), BackEnd.currentUserID,))
    elif currentStatus.get() == 'Booked': # Update the table status to booked
        cursor.execute("""UPDATE Tables SET booked=(?), available=(?) WHERE tableNO=(?) AND userID=(?)""", 
                       (1,0,selectedTableRow[0].item(selectedTableRow[1], 'values')[0].strip('()'), BackEnd.currentUserID,))    
    else: # Update the table status to unavailable
        cursor.execute("""UPDATE Tables SET booked=(?), available=(?) WHERE tableNO=(?) AND userID=(?)""", 
                       (0,0,selectedTableRow[0].item(selectedTableRow[1], 'values')[0].strip('()'), BackEnd.currentUserID,))
    conn.commit()
    conn.close()
    # Clears all the current tables
    for row in availableTables.get_children():
        availableTables.delete(row)
    for row in bookedTables.get_children():
        bookedTables.delete(row)
    for row in unavailableTables.get_children():
        unavailableTables.delete(row)
    # Calls the functions to retrieve the tables and sort them
    allTables = []
    retrieveTables()
    sortTables()
    saveTableStatusButton.place_forget() # Hides the save button again
    updateTableStatusButton.place(relx=0.5, rely=0.8, anchor='center') # Places the button
    tableStatusDropDown.place_forget() # Hides the drop down menu
    selectedTableRow = -1 # Resets the selected table row variable
    # Configures the table status labels
    canvasTableNumber.configure(text='Table Number: -')
    canvasTableStatus.configure(text='Table Status: -')
    canvasSeatNumber.configure(text='No. of seats: -')

# Creates a button that allows the user to save the table status changes
saveTableStatusButton = Button(tableStatusCanvas, text='Save', command=saveTableStatusFunc,
                                 bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-10)
                                 ,borderwidth=3, relief='solid')

# -----------------------------------------------------------------------------------------------------------------
# Creates labels to indicate to the user what each table represents
availableTablesLabel = Label(serviceModeTablesScreen, text='Available ✔️', bg=BackEnd.backgroundColour2, 
                             fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-10) ,borderwidth=3, relief='solid')
availableTablesLabel.place(relx=0.015, rely=0.09, anchor='sw', relwidth=0.237) # Places the label

bookedTablesLabel = Label(serviceModeTablesScreen, text='Booked 📕', bg=BackEnd.backgroundColour2, 
                             fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-10) ,borderwidth=3, relief='solid')
bookedTablesLabel.place(relx=0.27, rely=0.09, anchor='sw', relwidth=0.237) # Places the label

unavailableTablesLabel = Label(serviceModeTablesScreen, text='In Use ⛔', bg=BackEnd.backgroundColour2, 
                             fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-10) ,borderwidth=3, relief='solid')
unavailableTablesLabel.place(relx=0.525, rely=0.09, anchor='sw', relwidth=0.237) # Places the label
# ------------------------------------------------------------------------------------------------------------------
# Creates a function that allows the user to exit service mode
def exitServiceModeTablesScreen():
    global allTables
    allTables = []
    BackEnd.currentScreen = softwareFunctionsMenu # Updates the current screen variable
    serviceModeScreen.pack_forget() # Hides the service mode screen
    serviceModeTablesScreen.pack_forget() # Hides the service mode tables screen
    softwareFunctionsMenu.pack(fill='both', expand=True) # Displays the software functions menu
    softwareFunctionsMenu.focus_set() # Sets focus on the functions menu screen

# Creates a button that allows the user to exit the service mode screen
exitServiceModeTablesButton = Button(serviceModeTablesScreen, fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2, font=('Helvetica', BackEnd.fontSize-10),
                               text='↩ Back', command=exitServiceModeTablesScreen, borderwidth=3, relief='solid')
exitServiceModeTablesButton.place(relx=0.05,rely=0.95, anchor='center') # Places the button

# Creates a function that allows the user to access the ordering operations of the service mode
def serviceModeFunc():
    BackEnd.currentScreen = serviceModeScreen # Sets the current screen to the ordering operations screen
    serviceModeTablesScreen.pack_forget() # Hides the service mode screen
    serviceModeScreen.pack(fill='both', expand=True) # Displays the screen
    serviceModeScreen.focus_set() # Sets focus to the table operations screen

# Creates a button to allow the user to access the ordering operations of the service mode
serviceModeTablesButton = Button(serviceModeTablesScreen, text='Menu 📖', bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                 font=('Helvetica', BackEnd.fontSize-10), command=serviceModeFunc, borderwidth=3, relief='solid')
serviceModeTablesButton.place(relx=0.23, rely=0.95, anchor='center', relwidth=0.15) # Places the button