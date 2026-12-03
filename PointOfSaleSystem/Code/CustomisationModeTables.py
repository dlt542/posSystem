# MODULE 1.2 CUSTOMISATION MODE: TABLES

# imports libraries / modules
import BackEnd
import CustomisationMode
from ServiceMode import *
from BackEnd import *

trackTables = [] # A global variable that keeps track of all the tables linked to a user's account

# Creates an exit screen button:

exitCustomiseTablesButton = Button(customiseTablesScreen, text='↩ Back', bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                     font=('Helvetica', BackEnd.fontSize-10), command=lambda: CustomisationMode.exitCustomisationMode(customiseTablesScreen, customisationMainMenuScreen), borderwidth=3, relief='solid')
exitCustomiseTablesButton.place(relx=0.05,rely=0.95,anchor="center") # Places the exit button

# ----------------------------------------------------------------------------------

# Creates a treeview table displaying the current existing tables of the user's account:
tablesTreeview = ttk.Treeview(customiseTablesScreen, columns=('tableID', 'seats'), show='headings', style='tablesStyle.Treeview')

# Formates the columns of the table
tablesTreeview.column('tableID', anchor=CENTER, width=350)
tablesTreeview.column('seats', anchor=CENTER, width=600)
tablesTreeview['show']=['headings']

# Formates the headings of each tables
tablesTreeview.heading('tableID', text='Table NO.', anchor=W)
tablesTreeview.heading('seats', text='No. of Seats', anchor=W)

tablesTreeview.place(relx=0.5, rely=0.03, anchor='n', relheight=0.9) # Places the table

# ----------------------------------------------------------------------------------------------

# Creates an 'add table' canvas:
addTableCanvas = Canvas(customiseTablesScreen, bg=BackEnd.backgroundColour2,
                        width=1800, height=2300)

numOfSeats = IntVar() # Creates a variable that keeps track of the user's input (i.e. the number of seats)

addTableInputBox = Entry(addTableCanvas, bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                         font=('Helvetica', BackEnd.fontSize), textvariable=numOfSeats, borderwidth=3, relief='solid')
addTableLabel = Label(addTableCanvas, bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                      font=('Helvetica', BackEnd.fontSize))

# Creates a function that displays the 'add new table' canvas:
def displayAddNewTableFunc():
    global addTableLabel
    addTableCanvas.place(relx=0.5, rely=0.5, anchor='center') # Places the canvas
    addTableButton.place_forget()
    updateTableButton.place_forget()
    addTableLabel.configure(text=f'Adding New Table\nEnter the number of Seats:')

    # A button that displays the 'add new table' canvas
addTableButton = Button(customiseTablesScreen, text='Add New Table', bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                        command=displayAddNewTableFunc, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')

addTableInputBox.place(relx=0.5, rely=0.6, anchor='center') # Places the input box
addTableLabel.place(relx=0.5, rely=0.4, anchor='center') # Places the label
addTableButton.place(relx=0.8, rely=0.8, anchor='center', relwidth=0.2) # Places the button

# Creates a function that retrives all the tables saved in the user's account
def retrieveAllTables():
    global tablesTreeview
    global trackTables
    allSavedTables = []
    trackTables = []
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute("""SELECT * FROM Tables WHERE userID=(?) ORDER BY tableNO ASC""", (BackEnd.currentUserID,)) # Retrieves all the information about tables
    for table in cursor.fetchall():
        allSavedTables.append([table[0], table[2]])
    conn.commit()
    conn.close()
    for table in allSavedTables:
        trackTables.append(table[0]) # Appends the tableNO to the 'track tables' global variable
        tablesTreeview.insert(parent='', values=(f'({allSavedTables.index(table)+1})',table[1]), index='end')

# Creates a function that adds (creates) a new table to the user's account:
def addNewTableFunc():
    global addTableLabel
    conn = sqlite3.connect("NEAaccountDatabase.db")
    cursor = conn.cursor()
    if not numOfSeats.get(): # If the input is blank, end the function
        conn.commit()
        conn.close()
        return
    if numOfSeats.get() > 0: # If the number of seats inputted is > 0 (i.e. if the input is valid)
        cursor.execute("""INSERT INTO Tables (userID, seats, booked, available) VALUES ((?),(?),(?),(?))""", (BackEnd.currentUserID, numOfSeats.get(), 0, 1,))
        conn.commit()
        conn.close()
    else: # If the number of seats <= 0 (i.e. the input is invalid)
        addTableLabel.configure(text='Invalid Input. Try Again.')
        addTableLabel.after(1200, lambda: addTableLabel.configure(text=f'Adding New Table\nEnter the number of Seats:'))
        conn.commit()
        conn.close()
        return # Ends the function
    # Updates the tables treeview:
    for row in tablesTreeview.get_children():
        tablesTreeview.delete(row)
    addTableCanvas.place_forget()
    addTableButton.place(relx=0.8, rely=0.8, anchor='center', relwidth=0.2)
    updateTableButton.place(relx=0.8, rely=0.9, anchor='center', relwidth=0.2)
    retrieveAllTables() # Calls a function that retrieves all the saved (and updated) tables
    numOfSeats.set('')

saveNewTable = Button(addTableCanvas, text='Add New Table', command=addNewTableFunc, bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                      font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
saveNewTable.place(relx=0.5, rely=0.8, anchor='center', relwidth=0.4) # Places the button

# Creates a function that adds (creates) a new table to the user's account and bind it to the return key:
def addNewTableFunc2(event):
    global addTableLabel
    conn = sqlite3.connect("NEAaccountDatabase.db")
    cursor = conn.cursor()
    if not numOfSeats.get(): # If the input is blank, end the function
        conn.commit()
        conn.close()
        return
    if numOfSeats.get() > 0: # If the number of seats inputted is > 0 (i.e. if the input is valid)
        cursor.execute("""INSERT INTO Tables (userID, seats, booked, available) VALUES ((?),(?),(?),(?))""", (BackEnd.currentUserID, numOfSeats.get(), 0, 1,))
        conn.commit()
        conn.close()
    else: # If the number of seats <= 0 (i.e. the input is invalid)
        addTableLabel.configure(text='Invalid Input. Try Again.')
        addTableLabel.after(1200, lambda: addTableLabel.configure(text=f'Adding New Table\nEnter the number of Seats:'))
        conn.commit()
        conn.close()
        return # Ends the function
    # Updates the tables treeview:
    for row in tablesTreeview.get_children():
        tablesTreeview.delete(row)
    addTableCanvas.place_forget()
    addTableButton.place(relx=0.8, rely=0.8, anchor='center', relwidth=0.2)
    updateTableButton.place(relx=0.8, rely=0.9, anchor='center', relwidth=0.2)
    retrieveAllTables() # Calls a function that retrieves all the saved (and updated) tables
    numOfSeats.set('')

addTableInputBox.bind('<Return>', addNewTableFunc2) # Binds the function to the return key

# Creates a back button for the canvas:
def backAddNewTable():
    for row in tablesTreeview.get_children():
     tablesTreeview.delete(row)
    addTableCanvas.place_forget()
    addTableButton.place(relx=0.8, rely=0.8, anchor='center', relwidth=0.2)
    updateTableButton.place(relx=0.8, rely=0.9, anchor='center', relwidth=0.2)
    retrieveAllTables() # Calls a function that retrieves all the saved (and updated) tables

backNewTableButton = Button(addTableCanvas, text='Back', bg=BackEnd.backgroundColour2, command=backAddNewTable,
                            fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
backNewTableButton.place(relx=0.5, rely=0.9, anchor='center', relwidth=0.4) # Places the button

# ---------------------------------------------------------------------------------------------------------

# Creates an 'update table' canvas:
updateTableCanvas = Canvas(customiseTablesScreen, bg=BackEnd.backgroundColour2, width=1800, height=2300)

updateTableInputBox = Entry(updateTableCanvas, bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                         font=('Helvetica', BackEnd.fontSize), textvariable=numOfSeats, borderwidth=3, relief='solid')
updateTableLabel = Label(updateTableCanvas, text='Update Table\nNumber of seats:', bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                      font=('Helvetica', BackEnd.fontSize))

updateTableInputBox.place(relx=0.5, rely=0.6, anchor='center') # Places the input box
updateTableLabel.place(relx=0.5, rely=0.4, anchor='center') # Places the label

# Creates a function that displays the 'update table canvas':
def displayUpdateTableFunc():
            global numOfSeats
            conn = sqlite3.connect('NEAaccountDatabase.db')
            cursor = conn.cursor()
            cursor.execute('''SELECT tableNO FROM Tables WHERE userID=(?)''', (BackEnd.currentUserID,))
            temp = cursor.fetchall()
            selectedRow = tablesTreeview.item(tablesTreeview.selection()[0], 'values')[0]
            for i in temp:
                if str(temp.index(i)+1) == selectedRow.strip('()'):
                    tableNO = i[0]
                    break
            cursor.execute('''SELECT seats FROM Tables WHERE tableNO=(?) AND userID=(?)''',(tableNO, BackEnd.currentUserID,))
            numOfSeats.set(cursor.fetchone()[0])
            conn.commit()
            conn.close()
            updateTableCanvas.place(relx=0.5, rely=0.5, anchor='center') # Places the canvas
            addTableButton.place_forget()
            updateTableButton.place_forget()

    # Creates a button that runs the 'display update table canvas' function
updateTableButton = Button(customiseTablesScreen, text='Update / Delete Table', command=displayUpdateTableFunc, bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                           font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
updateTableButton.place(relx=0.8, rely=0.9, anchor='center', relwidth=0.2) # Places the button

# Creates a function that saves the changes made to an existing table:
def saveUpdateTableFunc():
    if numOfSeats.get() > 0: # Checks if the input is valid 
        # Connect's to the user's database
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        cursor.execute("""SELECT tableNO FROM Tables WHERE userID=(?)""", (BackEnd.currentUserID,))
        temp = cursor.fetchall()
        selectedRow = tablesTreeview.item(tablesTreeview.selection()[0], 'values')[0]
        for i in temp:
                if str(temp.index(i)+1) == selectedRow.strip('()'):
                    tableNum = i[0]
                    break
        # Updates the user's database
        cursor.execute("""UPDATE Tables SET seats=(?) WHERE tableNO=(?) AND userID=(?)""", (numOfSeats.get(), tableNum, BackEnd.currentUserID,))
        conn.commit()
        conn.close()
        updateTableCanvas.place_forget()
        updateTableButton.place(relx=0.8, rely=0.9, anchor='center', relwidth=0.2) 
        addTableButton.place(relx=0.8, rely=0.8, anchor='center', relwidth=0.2)
        # Refreshes the tables column
        for row in tablesTreeview.get_children():
            tablesTreeview.delete(row)
        retrieveAllTables()
        numOfSeats.set('')
    else: # If the input is invalid, change the text to alert the user
         updateTableLabel.configure(text='Invalid Input. Try again.')
         updateTableLabel.after(1200, lambda: updateTableLabel.configure(text=f'Update Table\nEnter the number of Seats:'))

saveUpdateTableButton = Button(updateTableCanvas, text='Save', command=saveUpdateTableFunc, bg=BackEnd.backgroundColour2,
                               fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid') 
saveUpdateTableButton.place(relx=0.5, rely=0.8, anchor='center', relwidth=0.4)# Places the button

# Creates a function that allows the user to delete an existing table:
def deleteTableFunc():
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        cursor.execute("""SELECT tableNO FROM Tables WHERE userID=(?)""", (BackEnd.currentUserID,))
        temp = cursor.fetchall()
        selectedRow = tablesTreeview.item(tablesTreeview.selection()[0], 'values')[0]
        for i in temp:
                if str(temp.index(i)+1) == selectedRow.strip('()'):
                    tableNum = i[0]
                    break
        cursor.execute("""DELETE FROM Tables WHERE tableNO=(?) AND userID=(?)""", (tableNum, BackEnd.currentUserID,))
        conn.commit()
        conn.close()
        updateTableCanvas.place_forget()
        updateTableButton.place(relx=0.8, rely=0.9, anchor='center', relwidth=0.2)
        addTableButton.place(relx=0.8, rely=0.8, anchor='center', relwidth=0.2)
        for row in tablesTreeview.get_children():
            tablesTreeview.delete(row)
        retrieveAllTables()
        numOfSeats.set('')

    # Binds this function to a button
deleteTableButton = Button(updateTableCanvas, bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour, command=deleteTableFunc,
                           text='Delete Table',
                           font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
deleteTableButton.place(relx=0.5, rely=0.9, anchor='center', relwidth=0.4) # Places the button