# MODULE 1.1 SERVICE MODE

# Imports libraries / modules
import BackEnd
import ServiceModeTables
from BackEnd import *
from ServiceModeTables import *
from tkinter import ttk

# Create all the global variables to be used within functions
unselectedItem = -1
    # A global array that stores the categories selected by the user:
selectedCategories = []
    # A global array that stores the quantity, name and price of the selected items:
orderTableArray = []

# Creates a style object to customise the tables on the interface
style = ttk.Style()

# Creates a table for exisiting categories
categoryTable = ttk.Treeview(serviceModeScreen, columns=('Name'), show='headings', style='Treeview')
categoryTable.place(relx=0.75, rely=0.03, anchor='nw', relheight=0.85) # Places the table
# Creates a table for exisiting menu items
itemTable = ttk.Treeview(serviceModeScreen, columns=('Name'), show='headings', style='itemTableStyle.Treeview')
itemTable.place(relx=0.48, rely=0.03, anchor='nw', relheight=0.85) # Places the table

# Formates the columns on the tables
    # Category table:
categoryTable.column('Name', anchor=W, width=950)
categoryTable['show']=['headings']
    # Item table:
itemTable.column('Name', anchor=W, width=950)
itemTable['show']=['headings']

# Formates the headings on the tables
    # Category table:
categoryTable.heading('#0', text='')
categoryTable.heading('Name', text='Category', anchor=W)
    # Item table:
itemTable.heading('#0', text='')
itemTable.heading('Name', text='Item', anchor=W)

# Configure the colours of the tables
style.theme_use('default')
    # Category Table:
style.configure("Treeview", 
                fieldbackground=BackEnd.backgroundColour2,
                background=BackEnd.backgroundColour2,
                foreground=BackEnd.fontColour,
                rowheight=130,
                font=('Helvetica', BackEnd.fontSize-18)
                ,borderwidth=5, relief='solid')
style.configure('Treeview.Heading',
                foreground=BackEnd.fontColour,
                background=BackEnd.backgroundColour2,
                font=('Helvetica', BackEnd.fontSize-15, 'bold'),borderwidth=5, relief='solid')
style.map('Treeview', background=[('selected', BackEnd.backgroundColour1)], foreground=[('selected', BackEnd.fontColour)])
    # Item Table:
style.configure("itemTableStyle.Treeview",background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour, fieldbackground=BackEnd.backgroundColour2
                ,borderwidth=5, relief='solid')
style.map('itemTableStyle.Treeview', background=[('selected',BackEnd.backgroundColour1)],foreground=[('selected',BackEnd.fontColour)])

# Creates two tags that allow the selected category to change colour
categoryTable.tag_configure('selectedRow', background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour)
categoryTable.tag_configure('unselectedRow', background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour)

# Creates a function that places the selected menu item onto the order table
def placeMenuItems(event):
    global orderTableArray
    # Highlights the row of the item that has been selected
    style.map('itemTableStyle.Treeview', background=[('selected', BackEnd.backgroundColour1)], foreground=[('selected', BackEnd.fontColour)])
    try:
    # Creates a local variable that temporarily stores the value of the selected item on the item table:
        selectedItemName = itemTable.item(itemTable.selection()[0], 'values')[0]
        # Searches for the price of the item in the databse:
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        cursor.execute("""SELECT price FROM Items WHERE itemName = (?) AND userID=(?)""", (selectedItemName, BackEnd.currentUserID,))
        selectedItemPrice = cursor.fetchone()[0] # Assigns the value of the price to a local variable
        if [selectedItemName] not in orderTableArray: # If the item isn't already in the array:
            orderTableArray.append([selectedItemName]) # Appends the item to the order table
            orderTable.insert(parent='', values=('1'+'x', selectedItemName, selectedItemPrice), index='end')
        # Sets focus on the row automatically for user convenience:
            latestRowIndex = len(orderTable.get_children()) - 1  # Get the index of the last row    
            latestRowID = orderTable.get_children()[latestRowIndex]  # Get the ID of the last row
            orderTable.selection_set(latestRowID)  # Select the latest row
            orderTable.focus(latestRowID)  # Move focus to the selected row
        else: # If the item is already in the array:
            orderTableArray.append([selectedItemName]) # Appends the item to the order table
            # Updates the quantity and price of the item on the order table
            for item in orderTable.get_children(): 
                if orderTable.item(item, "values")[1] == selectedItemName:
                    orderTable.item(item, values=(str(orderTableArray.count([selectedItemName]))+'x', selectedItemName, float(orderTable.item(item, "values")[2])+selectedItemPrice))
                    # Set focus on the updated row for user convenience
                    orderTable.selection_remove(orderTable.selection())  # Remove previous selections
                    orderTable.selection_set(item)
                    orderTable.focus(item)
                    break  # Exit the loop once updated
        conn.commit()
        conn.close()
        orderTableTotalItems.configure(text='Items: '+str(len(orderTableArray))) # Updates the total items label
        totalPrice = sum(float(orderTable.item(row, 'values')[2]) for row in orderTable.get_children()) # Gets the total price of the items
        orderTableTotalPrice.configure(text=f'Total: £{totalPrice:.2f}') # Updates the total items label
    except:
            pass # Passes if there is an error
itemTable.bind("<<TreeviewSelect>>", placeMenuItems) # Binds the item table to the placeMenuItems function

# Creates a function that searches the saved menu items based on the categories entered
def searchMenuItems():
 try:
    #  Clear the current items on the items table:
    for item in itemTable.get_children():
        itemTable.delete(item)
    selectedItems = [] # A local variable that temporarily stores the names of the selected items
    selectedCategoryIDs = [] # A local variable that temporarily stores the IDs of the selected categories
    global selectedCategories
    if len(selectedCategories) > 0: # If there are any selected categories:
        categoryValues = []
        # Get the values of the selected row
        for i in selectedCategories:
            categoryValues.append((categoryTable.item(i, 'values'))[0])
        # Searches the user database for menu item IDs that correspond to the selected category names
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        for value in categoryValues:
            # Select the categoryIDs that have the same IDs as the selected ones
            cursor.execute("""SELECT categoryID FROM Categories WHERE categoryName=(?) AND userID =(?)""",
                       (value, BackEnd.currentUserID,))
            temp1 = cursor.fetchone()
            selectedCategoryIDs.append(temp1[0])
        for id in selectedCategoryIDs:
                # Searches the user database for item IDs that correspond to the category IDs
                cursor.execute("""SELECT itemID FROM CategoryItem WHERE (category1=(?) OR category2=(?) OR category3=(?)) AND userID = (?)""", 
                               (id,id,id,BackEnd.currentUserID,))
                selectedItems.append(cursor.fetchall())
        temp2 = []
        for array in selectedItems:
            for num in array:
                temp2.append(num[0])  
        for i in set(temp2):
            if temp2.count(i) == len(selectedItems):
                # Searches the name of the item that has all the selected category IDs linked to it
                cursor.execute("""SELECT itemName FROM Items WHERE itemID = (?) AND userID = (?)""",
                               (i, BackEnd.currentUserID,))
                itemTable.insert(parent='', values=(cursor.fetchone()[0],), index='end')
        conn.commit()
        conn.close()
        itemTable.update_idletasks() # Updates the item Table
 except:
     pass # Passes if an error occurs

# Highlights the rows on the table that are selected
def serviceModeHighlightRow(event):
    global selectedCategories
    try:
        # Checks if the selected row already has been selected beforehand
        if categoryTable.selection()[0] not in selectedCategories: # If it has not already been selected:
                # Changes the colour of the selected row:
            style.map('Treeview', background=[('selected', BackEnd.backgroundColour1)], foreground=[('selected', BackEnd.fontColour)])
            selectedCategories.append(categoryTable.selection()[0])
            for row in selectedCategories: # For each category that has been selected:
                categoryTable.item(row, tags='selectedRow') # Highlight the selected categories
        else: # If the category has already been selected:
            unselectedItem = categoryTable.selection()[0] 
                #  Changes the colour of the selected row:
            style.map('Treeview', background=[('selected', BackEnd.backgroundColour2)], foreground=[('selected', BackEnd.fontColour)])
            # Remove the highlight to indicate it has been unselected
            categoryTable.item(categoryTable.selection()[0], tags='unselectedRow')
            selectedCategories.remove(categoryTable.selection()[0]) # Remove the category from the selectedCategories array
        searchMenuItems() # Runs the function that searches the items that correalate to the selected categories
    except:
        pass # Passes if an error occurs
categoryTable.bind("<<TreeviewSelect>>", serviceModeHighlightRow) # Binds the serviceModeHighlightRow function to the categories table

# Creates a function that retrieves the saved categories of the account currently logged in
def retrieveCategories():
 if BackEnd.currentUserID > -1: # If there is an account logged in:
    allCategories = []
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute("""SELECT categoryName FROM Categories WHERE userID = (?) ORDER BY categoryName ASC""", (BackEnd.currentUserID,))
    for i in cursor.fetchall():
        allCategories.append(i[0])
    for category in range(len(allCategories)):
        categoryTable.insert(parent='', values=(allCategories[category],), index='end')
    for item in categoryTable.get_children():
          categoryTable.item(item, tags=('unselectedRow'))  # Apply the tag to existing rows
    conn.commit()
    conn.close()
categoryTable.update_idletasks()

# Creates a scroll bar for the category table:
# Creates a style object for the scroll bars
style.configure("Vertical.TScrollbar",
                troughcolor=BackEnd.backgroundColour1,  # Background of the scrollbar track
                background=BackEnd.backgroundColour2,  # Scrollbar color
                bordercolor='Black',  # Border color
                arrowcolor=BackEnd.fontColour,  # Arrows color
                gripcount=0,  # No grip lines inside the scrollbar
                borderwidth=3, # Sets border width of the scrollbars
                relief="solid", # Flat style
                width=40)  # Sets width of the scrollbars

# Create a vertical scrollbar (LEFT side of categoryTable)
categoryTableScrollbar = ttk.Scrollbar(serviceModeScreen, orient="vertical", command=categoryTable.yview)
categoryTable.configure(yscrollcommand=categoryTableScrollbar.set)

# Place the scrollbar to the LEFT of the categoryTable
categoryTableScrollbar.place(relx=0.738, rely=0.03, anchor='nw', relheight=0.85)  # Adjust width for a bigger scrollba

# Create a vertical scrollbar (LEFT side of itemTable)
itemTableScrollbar = ttk.Scrollbar(serviceModeScreen, orient="vertical", command=itemTable.yview)
itemTable.configure(yscrollcommand=itemTableScrollbar.set)

# Place the scrollbar to the LEFT of the itemTable
itemTableScrollbar.place(relx=0.468, rely=0.03, anchor='nw', relheight=0.85)  # Adjust width for a bigger scrollbar

# ----------------------------------------------------------------------------------------------------------------

# Creates a style object for the order table:
orderTableStyle = ttk.Style()
# Configure the colours of the tables
orderTableStyle.theme_use('default')
    # Order Table:
orderTableStyle.configure("orderTableStyle.Treeview", 
                fieldbackground=BackEnd.backgroundColour2,
                background=BackEnd.backgroundColour2,
                foreground=BackEnd.fontColour,
                rowheight=130,
                font=('Helvetica', BackEnd.fontSize-18)
                ,borderwidth=5, relief='solid')
orderTableStyle.configure('orderTableStyle.Treeview.Heading',
                foreground=BackEnd.fontColour,
                background=BackEnd.backgroundColour2,
                font=('Helvetica', BackEnd.fontSize-15, 'bold')
                ,borderwidth=5, relief='solid')
orderTableStyle.map('orderTableStyle.Treeview', background=[('selected', BackEnd.backgroundColour1)])

# Creates the order table:
orderTable = ttk.Treeview(serviceModeScreen, columns=['Quantity', 'Name', 'Price'], show='headings', style='orderTableStyle.Treeview')
orderTable.place(relx=0.005, rely=0.03, anchor='nw', relheight=0.75) # Places the table

# Formates the columns on the order table
orderTable.column('Quantity', anchor=CENTER, width=300)
orderTable.column('Name', anchor=W, width=950)
orderTable.column('Price', anchor=W, width=300)
orderTable['show']=['headings']
# Formates the headings on the order table
orderTable.heading('#0', text='')
orderTable.heading('Quantity', text='QTY.', anchor=CENTER)
orderTable.heading('Name', text='Name', anchor=CENTER)
orderTable.heading('Price', text='Price', anchor=CENTER)

# Create a vertical scrollbar (LEFT side of orderTable)
orderTableScrollbar = ttk.Scrollbar(serviceModeScreen, orient="vertical", command=orderTable.yview)
orderTable.configure(yscrollcommand=orderTableScrollbar.set)

# Place the scrollbar to the LEFT of the orderTable
orderTableScrollbar.place(relx=0, rely=0.03, anchor='nw', relheight=0.75)  # Adjust width for a bigger scrollbar

# Creates a label that keeps track of the total number of items placed 
orderTableTotalItems = Label(serviceModeScreen, text=('Items: '+str(len(orderTableArray))), fg=BackEnd.fontColour,
                             bg=BackEnd.backgroundColour2, font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
orderTableTotalItems.place(relx=0.01, rely=0.79, anchor='nw') # Places the label

# Creates a label that keeps track of the total price of items placed 
orderTableTotalPrice = Label(serviceModeScreen, text=('Total: £0.00'), fg=BackEnd.fontColour,
                             bg=BackEnd.backgroundColour2, font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
orderTableTotalPrice.place(relx=0.2, rely=0.79, anchor='nw') # Places the label

# Creates a function that allows the user to increment the quantity of an item on the order table
def orderTableIncrement():
    global orderTableArray
    try:
        selectedItemName = orderTable.item(orderTable.selection()[0], 'values')[1] # Gets the value of the currently selected item
        orderTableArray.append([selectedItemName]) # Appends a copy of the item to the order table
        # Searches for the price of the item in the databse:
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        cursor.execute("""SELECT price FROM Items WHERE itemName = (?) AND userID=(?)""", (selectedItemName, BackEnd.currentUserID,))
        selectedItemPrice = cursor.fetchone()[0] # Assigns the value of the price to a local variable
        conn.commit()
        conn.close()
        # Updates the quantity and price of the item on the order table
        for item in orderTable.get_children(): 
            if orderTable.item(item, "values")[1] == selectedItemName:
                orderTable.item(item, values=(str(orderTableArray.count([selectedItemName]))+'x', selectedItemName, float(orderTable.item(item, "values")[2])+selectedItemPrice))
        orderTableTotalItems.configure(text='Items: '+str(len(orderTableArray))) # Updates the total items label
        totalPrice = sum(float(orderTable.item(row, 'values')[2]) for row in orderTable.get_children()) # Gets the total price of the items
        orderTableTotalPrice.configure(text=f'Total: £{totalPrice:.2f}') # Updates the total items label
    except:
        pass # Passes if an error occurs

# Creates a button for the user to increment the quantity of an item on the order table
orderTableIncrementButton = Button(serviceModeScreen, text='➕', bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                   font=('Helvetica', BackEnd.fontSize), command=orderTableIncrement, borderwidth=3, relief='solid')
orderTableIncrementButton.place(relx=0.438, rely=0.4, anchor='center', relheight=0.08, relwidth=0.055) # Places the button

# Creates a function that allows the user to decrement the quantity of an item on the order table
def orderTableDecrement():
    global orderTableArray
    try:
        selectedItemName = orderTable.item(orderTable.selection()[0], 'values')[1] # Gets the value of the currently selected item
        orderTableArray.remove([selectedItemName])
        # Searches for the price of the item in the databse:
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        cursor.execute("""SELECT price FROM Items WHERE itemName = (?) AND userID=(?)""", (selectedItemName, BackEnd.currentUserID,))
        selectedItemPrice = cursor.fetchone()[0] # Assigns the value of the price to a local variable
        conn.commit()
        conn.close()
        # Updates the quantity and price of the item on the order table
        for item in orderTable.get_children(): 
            if orderTable.item(item, "values")[1] == selectedItemName:
                orderTable.item(item, values=(str(orderTableArray.count([selectedItemName]))+'x', selectedItemName, float(orderTable.item(item, "values")[2])-selectedItemPrice))
        if orderTableArray.count([selectedItemName]) <= 0: # If there are no items of this kind left:
            orderTableDeleteRow()
        orderTableTotalItems.configure(text='Items: '+str(len(orderTableArray))) # Updates the total items label
        totalPrice = sum(float(orderTable.item(row, 'values')[2]) for row in orderTable.get_children()) # Gets the total price of the items
        orderTableTotalPrice.configure(text=f'Total: £{totalPrice:.2f}') # Updates the total items label
        # Sets focus on the next available row for user convenience:
        latestRowIndex = len(orderTable.get_children()) - 1  # Get the index of the last row
    except:
        pass # Passes if an error occurs

# Creates a button for the user to decrement the quantity of an item on the order table
orderTableDecrementButton = Button(serviceModeScreen, text='➖', bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                   font=('Helvetica', BackEnd.fontSize), command=orderTableDecrement, borderwidth=3, relief='solid')
orderTableDecrementButton.place(relx=0.438, rely=0.5, anchor='center', relheight=0.08, relwidth=0.055) # Places the button

# Creates a function that allows the user to delete all copies of an item on the order table
def orderTableDeleteRow():
    global orderTableArray
    try:
        selectedItemName = orderTable.item(orderTable.selection()[0], 'values')[1] # Gets the value of the currently selected item
        # Updates the quantity and price of the item on the order table
        orderTable.delete(orderTable.selection()[0]) # Delete the item (row) off the order table
        orderTableArray = [item for item in orderTableArray if item != [selectedItemName]] # Removes all copies of the item
        totalPrice = sum(float(orderTable.item(row, 'values')[2]) for row in orderTable.get_children()) # Gets the total price of the items
        orderTableTotalPrice.configure(text=f'Total: £{totalPrice:.2f}') # Updates the total items label
        orderTableTotalItems.configure(text='Items: '+str(len(orderTableArray))) # Updates the total items label
        # Sets focus on the next available row for user convenience:
        latestRowIndex = len(orderTable.get_children()) - 1  # Get the index of the last row
        if latestRowIndex >= 0:  # Ensure there's at least one row
            latestRowID = orderTable.get_children()[latestRowIndex]  # Get the ID of the last row
            orderTable.selection_set(latestRowID)  # Select the latest row
            orderTable.focus(latestRowID)  # Move focus to the selected row
    except:
        pass # Passes if an error occurs

# Creates a button for the user to delete a row off the order table
orderTableDeleteRowButton = Button(serviceModeScreen, text='Delete\nRow', bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                   font=('Helvetica', BackEnd.fontSize-12), command=orderTableDeleteRow, borderwidth=3, relief='solid')
orderTableDeleteRowButton.place(relx=0.438, rely=0.6, anchor='center', relheight=0.08, relwidth=0.055) # Places the button

# Creates a function that allows the user to all the entire order on the order table
def orderTableDeleteAll():
    global orderTableArray
    try:
        orderTableArray = [] # Makes the orderTableArray an empty array (aka. deletes all the placed items)
        for row in orderTable.get_children(): # Iterates through every row on the table to delete them
            orderTable.delete(row)
        orderTableTotalItems.configure(text='Items: 0') # Resets the total number of items
        orderTableTotalPrice.configure(text='Total: £0.00') # Resets the total cost of the items
    except:
        pass # Passes if an error occurs

# Creates a button for the user to delete the entire order on the order table
orderTableDeleteAllButton = Button(serviceModeScreen, text='Delete\nOrder', bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                   font=('Helvetica', BackEnd.fontSize-12), command=orderTableDeleteAll, borderwidth=3, relief='solid')
orderTableDeleteAllButton.place(relx=0.438, rely=0.7, anchor='center', relheight=0.08, relwidth=0.055) # Places the button

# ------------------------------------------------------------------------------------------------------------------
# Creates a function that allows the user to exit service mode
def exitServiceModeScreen():
    BackEnd.currentScreen = softwareFunctionsMenu # Updates the current screen variable
    serviceModeScreen.pack_forget() # Hides the service mode screen
    serviceModeTablesScreen.pack_forget() # Hides the service mode tables screen
    softwareFunctionsMenu.pack(fill='both', expand=True) # Displays the software functions menu
    softwareFunctionsMenu.focus_set() # Sets focus on the functions menu screen

# Places an exit button on the service mode screen
exitServiceModeButton = Button(serviceModeScreen, fg=BackEnd.fontColour, bg=BackEnd.backgroundColour2, font=('Helvetica', BackEnd.fontSize-10),
                               text='↩ Back', command=exitServiceModeScreen, borderwidth=3, relief='solid')
exitServiceModeButton.place(relx=0.05,rely=0.95, anchor='center') # Places the button

# --------------------------------------------------------------------------------------------------------------------
# Creates a function that allows the user to access the table operations of the service mode
def serviceModeTablesFunc():
    BackEnd.currentScreen = serviceModeTablesScreen # Sets the current screen to the table operations screen
    serviceModeScreen.pack_forget() # Hides the service mode screen
    serviceModeTablesScreen.pack(fill='both', expand=True) # Displays the screen
    serviceModeTablesScreen.focus_set() # Sets focus to the table operations screen
         # If statement checks if all the tables are empty
    tables = [ServiceModeTables.availableTables, ServiceModeTables.bookedTables, ServiceModeTables.unavailableTables]
    checkTables = sum(1 for i in tables if len(i.get_children())>0)
    if checkTables > 0:
        pass # If they aren't, nothing happens
    else: # If the tables are empty, retrieve tables information
        ServiceModeTables.retrieveTables() # Runs a function that retrieves all the table information
        ServiceModeTables.sortTables() # Runs a function that sorts the tables into sepearte categories based on their statuses

# Creates a button to allow the user to access the table operations of the service mode
serviceModeTablesButton = Button(serviceModeScreen, text='Tables 🪑', bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                 font=('Helvetica', BackEnd.fontSize-10), command=serviceModeTablesFunc, borderwidth=3, relief='solid')
serviceModeTablesButton.place(relx=0.23, rely=0.95, anchor='center', relwidth=0.15) # Places the button