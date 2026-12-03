# MODULE 1.2 CUSTOMISATION MODE

# Imports libraries / modules
import BackEnd
import ServiceMode
import AccountSettings
import CustomisationModeTables
from CustomisationModeTables import *
from BackEnd import *

# Intialise global variables:
selectedMenuCategory = -1 # The currently selected row of the menu categories table (-1 means no row is selected)
selectedMenuItem = -1 # The currently selected row of the menu items table

# Designing the password screen that should pop up when the user tries to enter customisation mode:
# Creates main text (label) on the screen
customisationPasswordText = Label(customisationPasswordScreen, text='Customisation Mode\n\nEnter Account Password 🔒', fg=BackEnd.fontColour,
                                          bg=BackEnd.backgroundColour1, font=('Helvetica', BackEnd.fontSize))
customisationPasswordText.place(relx=0.5, rely=0.4, anchor='center') # Places the label

# Creates an input box for the user to enter their password
customisationPassword = StringVar()
customisationPasswordInputBox = Entry(customisationPasswordScreen, textvariable=customisationPassword, fg=BackEnd.fontColour,
                                        bg=BackEnd.backgroundColour2, font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
customisationPasswordInputBox.place(relx=0.5, rely=0.6, anchor='center') # Places the input box

# Creates a function that checks if the password entered by the user is valid or not
def customisationPasswordCheck1(currentUserID):
    global customisationPassword
    conn = sqlite3.connect("NEAaccountDatabase.db")
    cursor = conn.cursor()
    # Gets the password of the current account logged in
    cursor.execute("""SELECT password FROM Accounts WHERE userID = (?)""", (currentUserID,))
    if cursor.fetchone()[0] == customisationPassword.get(): # If the password from the database matches the user's input:
        customisationPasswordScreen.pack_forget() # Hides the account settings password screen
        customisationMainMenuScreen.pack(fill='both', expand=True) # Displays the customisation menu
        customisationMainMenuScreen.focus_set() # Sets focus on the account settings screen
        AccountSettings.retrieveEmailPassword() # Calls a function that retrieves the account email and password of the account
        BackEnd.currentScreen = customisationMainMenuScreen # Updates the current screen variable
    else: # If the password doesn't match:
        # Notifies the user if the password is incorrect
        customisationPasswordText.configure(text='...')
        customisationPasswordText.after(800, lambda: customisationPasswordText.configure(text='Incorrect Password. Try Again'))

# Creates a button for the user to enter the password
customisationPasswordButton = Button(customisationPasswordScreen, text='Enter', fg = BackEnd.fontColour, bg = BackEnd.backgroundColour2,
                                       font=('Helvetica', BackEnd.fontSize-10), command=lambda: customisationPasswordCheck1(BackEnd.currentUserID)
                                       , borderwidth=3, relief='solid')
customisationPasswordButton.place(relx=0.5, rely=0.7, anchor='center') # Places the button

# Creates the same password check function but instead excepts the 'enter' button as a form of input
def customisationPasswordCheck2(event):
    global customisationPassword
    conn = sqlite3.connect("NEAaccountDatabase.db")
    cursor = conn.cursor()
    # Gets the password of the current account logged in
    cursor.execute("""SELECT password FROM Accounts WHERE userID = (?)""", (BackEnd.currentUserID,))
    if cursor.fetchone()[0] == customisationPassword.get(): # If the password from the database matches the user's input:
        customisationPasswordScreen.pack_forget() # Hides the account settings password screen
        customisationMainMenuScreen.pack(fill='both', expand=True) # Displays the customisation menu
        customisationMainMenuScreen.focus_set() # Sets focus on the account settings screen
        AccountSettings.retrieveEmailPassword() # Calls a function that retrieves the account email and password of the account
        BackEnd.currentScreen = customisationMainMenuScreen # Updates the current screen variable
    else: # If the password doesn't match:
        # Notifies the user if the password is incorrect
        customisationPasswordText.configure(text='...')
        customisationPasswordText.after(800, lambda: customisationPasswordText.configure(text='Incorrect Password. Try Again'))

customisationPasswordInputBox.bind('<Return>', customisationPasswordCheck2) # Binds the function to the enter key

# ------------------------------------------------------------------------------
# Designing the main menu of customisation mode:

# Creates a function that allows the user to access menu customisation:
def customiseMenuScreenFunc():
    customisationMainMenuScreen.pack_forget() # Hides the current screen
    customiseMenuScreen.pack(fill='both', expand=True) # Displays the menu customisation screen
    customiseMenuScreen.focus_set() # Sets focus on the menu customisation screen
    BackEnd.currentScreen = customiseMenuScreen # Updates the current screen variable
    if len(menuCategoriesTable.get_children()) > 0: # If the category table isn't empty
        pass # Nothing happens
    else: # If the categroy table is empty
        retrieveAllCategories() # Calls the functions that retrieves all the saved categories on the user's account

# Creates a function that allows the user to access tables customisation:
def customiseTablesScreenFunc():
    customisationMainMenuScreen.pack_forget() # Hides the current screen
    customiseTablesScreen.pack(fill='both', expand=True) # Displays the tables customisation screen
    customiseTablesScreen.focus_set() # Sets focus on the tables customisation screen
    BackEnd.currentScreen = customiseTablesScreen # Updates the current screen variable

    CustomisationModeTables.retrieveAllTables() # Retrieves all the saved tables from the user's account

# Adding two buttons (edit menu, edit tables)
customiseMenuOptionButton = Button(customisationMainMenuScreen, text='Edit Menu 📖', bg=BackEnd.backgroundColour2, command=customiseMenuScreenFunc,
                                   fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
customiseMenuOptionButton.place(relx=0.5, rely=0.4, anchor='center', relwidth=0.4) # Places the button

customiseTablesOptionButton = Button(customisationMainMenuScreen, text='Edit Tables 🪑', bg=BackEnd.backgroundColour2, command=customiseTablesScreenFunc,
                                   fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize), borderwidth=3, relief='solid')
customiseTablesOptionButton.place(relx=0.5, rely=0.6, anchor='center', relwidth=0.4) # Places the button

# Creates a function that allows the user to exit the screen
def exitcustomisationMainMenuScreen():
    customisationMainMenuScreen.pack_forget() # Hides the customisation menu screen
    customisationPasswordInputBox.delete(0, END)
    softwareFunctionsMenu.pack(fill='both', expand=True) # Displays the functions main menu
    softwareFunctionsMenu.focus_set() # Sets focus on the functions main menu
    BackEnd.currentScreen = softwareFunctionsMenu # Updates the current screen variable
        # Resets the order table on the service mode screen
    for row in ServiceMode.orderTable.get_children():
        ServiceMode.orderTable.delete(row)
    ServiceMode.orderTableArray = []
    ServiceMode.orderTableTotalItems.configure(text='Items: '+str(len(ServiceMode.orderTableArray)))
    totalPrice = sum(float(orderTable.item(row, 'values')[2]) for row in ServiceMode.orderTable.get_children())
    ServiceMode.orderTableTotalPrice.configure(text=f'Total: £{totalPrice:.2f}') # Updates the total items label

# Adds a button that allows the user to exit the screen
exitCustomisationMenuButton = Button(customisationMainMenuScreen, text='↩ Back', bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                     font=('Helvetica', BackEnd.fontSize-10), command=exitcustomisationMainMenuScreen, borderwidth=3, relief='solid')
exitCustomisationMenuButton.place(relx=0.05,rely=0.95,anchor="center") # Places the exit button

# ----------------------------------------------------------------------------------------------------------------
# MENU CUSTOMISATION:

# Creates a style object for the tables on the screen
customisationStyle = ttk.Style()
# Configure the colours of the tables
customisationStyle.theme_use('default')
customisationStyle.configure('customisationStyle.Treeview',
                             bg=BackEnd.backgroundColour1,
                             fg=BackEnd.fontColour,
                             rowheight=130,
                             font=('Helvetica', BackEnd.fontSize-18)
                            ,borderwidth=5, relief='solid')
customisationStyle.configure('customisationStyle.Treeview.Heading',
                foreground=BackEnd.fontColour,
                background=BackEnd.backgroundColour2,
                font=('Helvetica', BackEnd.fontSize-15, 'bold'),borderwidth=5, relief='solid')
customisationStyle.map('customisationStyle.Treeview', background=[('selected', BackEnd.backgroundColour1)], foreground=[('selected', BackEnd.fontColour)])
# Creates two tables to be displayed on the screen (categories table and items table)
menuCategoriesTable = ttk.Treeview(customiseMenuScreen, columns=('Name'), show='headings', style='customisationStyle.Treeview')
menuCategoriesTable.place(relx=0.14, rely=0.14, anchor='nw', relheight=0.65) # Places the table

menuItemsTable = ttk.Treeview(customiseMenuScreen, columns=('Name', 'Price'), show='headings', style='customisationStyle.Treeview')
menuItemsTable.place(relx=0.54, rely=0.14, anchor='nw', relheight=0.65) # Places the table

# Formates the columns on the tables
    # Categories table:
menuCategoriesTable.column('Name', anchor=W, width=950)
menuCategoriesTable['show']=['headings']
    # Items table: 
menuItemsTable.column('Name', anchor=W, width=950)
menuItemsTable.column('Price', anchor=W, width=300)
menuItemsTable['show']=['headings']

# Formates the headings on the table
    # Category table:
menuCategoriesTable.heading('#0', text='')
menuCategoriesTable.heading('Name', text='Categories', anchor=W)
    # Items 
menuItemsTable.heading('#0', text='')
menuItemsTable.heading('Name', text='Items', anchor=W)
menuItemsTable.heading('Price', text='Price', anchor=W)

# -------------------------------------------------------------------------------------------

# Creates a function that retrieves the saved categories of the account currently logged in
def retrieveAllCategories():
 if BackEnd.currentUserID > -1: # If there is an account logged in:
    allCategories = []
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute("""SELECT categoryName FROM Categories WHERE userID = (?) ORDER BY categoryName ASC""", (BackEnd.currentUserID,))
    for i in cursor.fetchall():
        allCategories.append(i[0],)
    for category in range(len(allCategories)):
        menuCategoriesTable.insert(parent='', values=(allCategories[category],), index='end')
    conn.commit()
    conn.close()

# Creates a function that searches the saved menu items based on the categories entered
def searchAllMenuItems(event):
        try:
            #  Clear the current items on the items table:
            for item in menuItemsTable.get_children():
                menuItemsTable.delete(item)
                # Gets the name of the selected category
            selectedCategory = (menuCategoriesTable.item(menuCategoriesTable.selection()[0], 'values'[0]))[0]
                # Finds the items that are linked to the selected category:
            conn = sqlite3.connect('NEAaccountDatabase.db')
            cursor = conn.cursor()
            cursor.execute("""SELECT categoryID FROM Categories WHERE categoryName=(?) AND userID=(?)""", (selectedCategory, BackEnd.currentUserID,))
            temp1 = cursor.fetchone()[0]
            cursor.execute("""SELECT itemID FROM CategoryItem WHERE (category1=(?) OR category2=(?) OR category3=(?)) AND userID=(?)""", (temp1, temp1, temp1, BackEnd.currentUserID,))
            temp2 = cursor.fetchall()
            for item in temp2:
                cursor.execute("""SELECT itemName, price FROM Items WHERE itemID=(?) AND userID=(?)""", (item[0], BackEnd.currentUserID,))
                temp3 = cursor.fetchone()
                if temp3:
                        menuItemsTable.insert(parent='', values=(temp3[0], temp3[1]), index='end')
            conn.commit()
            conn.close()
        except:
            pass

menuCategoriesTable.bind('<<TreeviewSelect>>', searchAllMenuItems)

# Creates a function that displays the canvas of the user's choice
def placeCanvasFunc(table, canvas, coorx, coory):
    table.place_forget() # Hides the table
    canvas.place(relx=coorx, rely=coory, anchor='nw', relheight=0.65) # Places the canvas

# Creates a function that hides all buttons when it is needed:
def hideAllCustomiseButtons():
    updateCategoryButton.place_forget()
    updateItemsButton.place_forget()
    addCategoryButton.place_forget()
    addItemButton.place_forget()

# Creates a function that shows (displays) all buttons when it is needed:
def showAllCustomiseButtons():
    updateCategoryButton.place(relx=0.265, rely=0.85, anchor='center', relwidth=0.3)
    updateItemsButton.place(relx=0.68, rely=0.85, anchor='center', relwidth=0.3)
    addCategoryButton.place(relx=0.265, rely=0.95, anchor='center', relwidth=0.3)
    addItemButton.place(relx=0.68, rely=0.95, anchor='center', relwidth=0.3)

# -------------------------------------------------------------------------------------------------
# CREATES CANVASES THAT ALLOW THE USER TO UPDATE CATEGORIES / ITEMS:
    # UPDATE CATEGORY CANVAS:
updateCategoryCanvas = Canvas(customiseMenuScreen, background=BackEnd.backgroundColour2, width=1500, height=2000
                           , borderwidth=3, relief='solid')
# A function that displays the update category canvas:
def displayUpdateCategoryCanvas():
    global selectedMenuCategory
    try: # Checks if a category is selected:
        selectedMenuCategory = menuCategoriesTable.selection()[0]
        updateCategoryVar.set(menuCategoriesTable.item(selectedMenuCategory, 'values')[0])
        placeCanvasFunc(menuItemsTable, updateCategoryCanvas, 0.54, 0.14)
        hideAllCustomiseButtons()
    except:
        pass # Passes if no category is selected
updateCategoryButton = Button(customiseMenuScreen, text='Update / Delete Category', bg=BackEnd.backgroundColour2, command=displayUpdateCategoryCanvas,
                              fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
updateCategoryButton.place(relx=0.265, rely=0.85, anchor='center', relwidth=0.3) # Place the update category button

updateCategoryVar = StringVar()
updateCategoryInputBox = Entry(updateCategoryCanvas, background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                                 font=('Helvetica', BackEnd.fontSize), textvariable=updateCategoryVar, borderwidth=3, relief='solid')
updateCategoryText = Label(updateCategoryCanvas, text='Name (MAX 22 characters):', background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                             font=('Helvetica', BackEnd.fontSize))
updateCategoryInputBox.place(relx=0.5, rely=0.3, anchor='center') # Place the input box
updateCategoryText.place(relx=0.5, rely=0.2, anchor='center') # Place the label

# A function that saves the changes made:
def saveUpdateCategoryFunc():
    global updateCategoryVar
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute("""SELECT categoryID FROM Categories WHERE categoryName=(?) AND userID=(?)""", (menuCategoriesTable.item(selectedMenuCategory, 'values')[0], BackEnd.currentUserID,))
    if len(updateCategoryVar.get()) > 22: # Checks to see if the character limit is exceeded
        updateCategoryText.configure(text='Maximum 22 Characters.')
        updateCategoryText.after(1200, lambda: updateCategoryText.configure(text='Name (MAX 22 characters):'))
        return # Ends the function if the character limit is exceeded
    cursor.execute("""UPDATE Categories SET categoryName=(?) WHERE categoryID=(?) AND userID=(?)""", (updateCategoryVar.get(), cursor.fetchone()[0], BackEnd.currentUserID,))
    conn.commit()
    conn.close()
    for row in menuCategoriesTable.get_children():
        menuCategoriesTable.delete(row)
    for row in menuItemsTable.get_children():
        menuItemsTable.delete(row)
    # Refreshes the tables in service mode after the user updates a category:
    for row in ServiceMode.categoryTable.get_children():
        ServiceMode.categoryTable.delete(row)
    for row in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(row)
    retrieveAllCategories()
    placeCanvasFunc(updateCategoryCanvas, menuItemsTable, 0.54, 0.14)
    showAllCustomiseButtons()
# A button to call the save changes function:
updateCategorySaveButton = Button(updateCategoryCanvas, text='Save', bg=BackEnd.backgroundColour2, command=saveUpdateCategoryFunc,
                              fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
updateCategorySaveButton.place(relx=0.5, rely=0.7, anchor='center', relwidth=0.4) # Places the button

# Creates the 'save changes' function and binds it to the return key:
def saveUpdateCategoryFunc2(event):
    global updateCategoryVar
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute("""SELECT categoryID FROM Categories WHERE categoryName=(?) AND userID=(?)""", (menuCategoriesTable.item(selectedMenuCategory, 'values')[0], BackEnd.currentUserID,))
    if len(updateCategoryVar.get()) > 22: # Checks to see if the character limit is exceeded
        updateCategoryText.configure(text='Maximum 22 Characters.')
        updateCategoryText.after(1200, lambda: updateCategoryText.configure(text='Name (MAX 22 characters):'))
        return # Ends the function if the character limit is exceeded
    cursor.execute("""UPDATE Categories SET categoryName=(?) WHERE categoryID=(?) AND userID=(?)""", (updateCategoryVar.get(), cursor.fetchone()[0], BackEnd.currentUserID,))
    conn.commit()
    conn.close()
    for row in menuCategoriesTable.get_children():
        menuCategoriesTable.delete(row)
    for row in menuItemsTable.get_children():
        menuItemsTable.delete(row)
    # Refreshes the tables in service mode after the user updates a category:
    for row in ServiceMode.categoryTable.get_children():
        ServiceMode.categoryTable.delete(row)
    for row in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(row)
    retrieveAllCategories()
    placeCanvasFunc(updateCategoryCanvas, menuItemsTable, 0.54, 0.14)
    showAllCustomiseButtons()

updateCategoryInputBox.bind('<Return>', saveUpdateCategoryFunc2) # Binds the function to the return key

# Creates a function that deletes an existing category:
def deleteCategoryFunc():
    global updateCategoryVar
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute("""DELETE FROM Categories WHERE categoryName=(?) AND userID=(?)""", (menuCategoriesTable.item(selectedMenuCategory, 'values')[0], BackEnd.currentUserID,))
    conn.commit()
    conn.close()
    for row in menuCategoriesTable.get_children():
        menuCategoriesTable.delete(row)
    for row in menuItemsTable.get_children():
        menuItemsTable.delete(row)
    retrieveAllCategories()
    placeCanvasFunc(updateCategoryCanvas, menuItemsTable, 0.54, 0.14)
    showAllCustomiseButtons()
    # Refreshes the tables in service mode after the user updates a category:
    for row in ServiceMode.categoryTable.get_children():
        ServiceMode.categoryTable.delete(row)
    for row in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(row)
    if len(ServiceMode.categoryTable.get_children()) > 0: # If the category table is already set:
        pass # Nothing happens
    else: # If the category table isn't set
        ServiceMode.retrieveCategories() # Calls the function that retrieves the saved menu categories
deleteCategoryButton = Button(updateCategoryCanvas, text='Delete Category', bg=BackEnd.backgroundColour2, command=deleteCategoryFunc,
                              fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
deleteCategoryButton.place(relx=0.5, rely=0.9, anchor='center', relwidth=0.4) # Places the button)
# ------------------------------------------------------------------------------------------
    # UPDATE ITEMS CANVAS:
updateItemsCanvas = Canvas(customiseMenuScreen, background=BackEnd.backgroundColour2, width=1500, height=2000
                           , borderwidth=3, relief='solid')
# A function that displays the update item canvas:
def displayUpdateItemsCanvas():
    global selectedMenuItem
    try: # Checks if an item is selected:
        selectedMenuItem = menuItemsTable.selection()[0]
        updateItemsNameVar.set(menuItemsTable.item(selectedMenuItem, 'values')[0])
        updateItemsPriceVar.set(float(menuItemsTable.item(selectedMenuItem, 'values')[1]))  
        placeCanvasFunc(menuCategoriesTable, updateItemsCanvas, 0.14, 0.14)
        hideAllCustomiseButtons()
        retrieveCategoriesDropDown()
    except: 
        pass # Passes if an item isn't selected
updateItemsButton = Button(customiseMenuScreen, text='Update / Delete Item', bg=BackEnd.backgroundColour2, command=displayUpdateItemsCanvas,
                              fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
updateItemsButton.place(relx=0.68, rely=0.85, anchor='center', relwidth=0.3) # Place the update item button

updateItemsNameVar = StringVar()
updateItemsPriceVar = DoubleVar()
updateItemsNameInputBox = Entry(updateItemsCanvas, background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                                 font=('Helvetica', BackEnd.fontSize), textvariable=updateItemsNameVar, borderwidth=3, relief='solid')
updateItemsPriceInputBox = Entry(updateItemsCanvas, background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                                 font=('Helvetica', BackEnd.fontSize), textvariable=updateItemsPriceVar, borderwidth=3, relief='solid')
updateItemsNameText = Label(updateItemsCanvas, text='Name (MAX 22 characters):', background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                             font=('Helvetica', BackEnd.fontSize))
updateItemsPriceText = Label(updateItemsCanvas, text='Price:', background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                             font=('Helvetica', BackEnd.fontSize))

# Creates a function that retrieves all exisiting categories to be implemented in a drop down menu
def retrieveCategoriesDropDown():
        dropDownCategories = []
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        cursor.execute("""SELECT categoryName FROM Categories WHERE userID = (?)""", (BackEnd.currentUserID,))
        temp = cursor.fetchall()
        for item in temp:
            dropDownCategories.append(item[0])
            # Update items drop down menus:
        menu = updateItemsDropDown1["menu"]
        menu.delete(0, "end")  # Clear existing options
        menu.add_command(label='-', command=lambda: dropDownFirstValue1.set(''))  # Empty option / Deselect option
        for option in dropDownCategories:
            menu.add_command(label=option, command=lambda value=option: dropDownFirstValue1.set(value))  
        menu = updateItemsDropDown2["menu"]
        menu.delete(0, "end")  # Clear existing options
        menu.add_command(label='-', command=lambda: dropDownFirstValue2.set(''))  # Empty option / Deselect option
        for option in dropDownCategories:
            menu.add_command(label=option, command=lambda value=option: dropDownFirstValue2.set(value))
        menu = updateItemsDropDown3["menu"]
        menu.delete(0, "end")  # Clear existing options
        menu.add_command(label='-', command=lambda: dropDownFirstValue3.set(''))  # Empty option / Deselect option
        for option in dropDownCategories:
            menu.add_command(label=option, command=lambda value=option: dropDownFirstValue3.set(value))
        cursor.execute("""SELECT itemID FROM Items WHERE itemName=(?) AND userID=(?)""", (menuItemsTable.item(selectedMenuItem, 'values')[0], BackEnd.currentUserID,))
        cursor.execute("""SELECT category1, category2, category3 FROM CategoryItem WHERE itemID=(?) AND userID=(?)""", (cursor.fetchone()[0], BackEnd.currentUserID,))
        temp2 = cursor.fetchall()
        cursor.execute("""SELECT categoryName FROM Categories WHERE categoryID=(?) or categoryID=(?) or categoryID=(?) AND userID=(?)""", (temp2[0][0], temp2[0][1], temp2[0][2], BackEnd.currentUserID,))
        temp3 = cursor.fetchall()
        dropDownFirstValue1.set('')
        dropDownFirstValue2.set('')
        dropDownFirstValue3.set('')
        if temp3[0][0] != '' and temp3[0][0] != '-':
            dropDownFirstValue1.set((temp3[0][0],)[0])  
        if temp3[1][0] != '' and temp3[1][0] != '-':
            dropDownFirstValue2.set((temp3[1][0],)[0])
        if temp3[2][0] != '' and temp3[2][0] != '-':
             dropDownFirstValue3.set((temp3[2][0],)[0]) 
        conn.commit()
        conn.close()

# Creates three drop down menus of existing categories
dropDownFirstValue1 = StringVar()
dropDownFirstValue2 = StringVar()
dropDownFirstValue3 = StringVar()

updateItemsDropDownLabel = Label(updateItemsCanvas, text='Categories:', background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                             font=('Helvetica', BackEnd.fontSize))
updateItemsDropDownLabel.place(relx=0.1, rely=0.5, anchor='w') # Places the label
    # Drop down table 1
updateItemsDropDown1 = OptionMenu(updateItemsCanvas, dropDownFirstValue1, '')
updateItemsDropDown1.configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
updateItemsDropDown1.place(relx=0.1, rely=0.6, anchor='w') # Places the drop down menu
updateItemsDropDown1['menu'].configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-5),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
    # Drop down table 2
updateItemsDropDown2 = OptionMenu(updateItemsCanvas, dropDownFirstValue2, '')
updateItemsDropDown2.configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
updateItemsDropDown2.place(relx=0.1, rely=0.75, anchor='w') # Places the drop down menu
updateItemsDropDown2['menu'].configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-5),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
    # Drop down table 3
updateItemsDropDown3 = OptionMenu(updateItemsCanvas, dropDownFirstValue3, '')
updateItemsDropDown3.configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
updateItemsDropDown3.place(relx=0.1, rely=0.9, anchor='w') # Places the drop down menu
updateItemsDropDown3['menu'].configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-5),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)

updateItemsNameInputBox.place(relx=0.5, rely=0.2, anchor='center') # Place the input box
updateItemsNameText.place(relx=0.5, rely=0.1, anchor='center') # Place the label
updateItemsPriceInputBox.place(relx=0.5, rely=0.4, anchor='center') # Place the input box
updateItemsPriceText.place(relx=0.5, rely=0.3, anchor='center') # Place the label

# A function that saves the changes made:
def saveUpdateItemsFunc():
    global updateItemsNameVar
    global updateItemsPriceVar
    global dropDownFirstValue1
    global dropDownFirstValue2
    global dropDownFirstValue3
    if dropDownFirstValue1.get() != '' or dropDownFirstValue2.get() != '' or dropDownFirstValue3.get() != '':
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        cursor.execute("""SELECT itemID FROM Items WHERE itemName=(?) AND userID=(?)""", (menuItemsTable.item(selectedMenuItem, 'values')[0], BackEnd.currentUserID,))
        itemID = cursor.fetchone()[0]
        if len(updateItemsNameVar.get()) > 22: # Checks to see if the character limit is exceeded
            updateItemsNameText.configure(text='Maximum 22 Characters.')
            updateItemsNameText.after(800, lambda: updateItemsNameText.configure(text='Name (MAX 22 characters):'))
            conn.commit()
            conn.close()
            return # Ends the function if the character limit is exceeded
        cursor.execute("""UPDATE Items SET itemName=(?), price=(?) WHERE itemID=(?) AND userID=(?)""", (updateItemsNameVar.get(),float(updateItemsPriceVar.get()), itemID, BackEnd.currentUserID,))
        cursor.execute("""SELECT categoryID FROM Categories WHERE (categoryName=(?) OR categoryName=(?) OR categoryName=(?)) AND userID=(?)""", (dropDownFirstValue1.get(), dropDownFirstValue2.get(), dropDownFirstValue3.get(), BackEnd.currentUserID,))
        temp = cursor.fetchall()
        temp1 = []
        countIndex = 0
        while countIndex < 3:
            if countIndex < len(temp):
                temp1.append(temp[countIndex][0])
            else:
                temp1.append('')
            countIndex += 1
        cursor.execute("""UPDATE CategoryItem SET category1=(?), category2=(?), category3=(?) WHERE userID=(?) AND itemID=(?)
                    """, (temp1[0], temp1[1], temp1[2], BackEnd.currentUserID, itemID,))
        conn.commit()
        conn.close()
        for row in menuCategoriesTable.get_children():
            menuCategoriesTable.delete(row)
        for row in menuItemsTable.get_children():
            menuItemsTable.delete(row)
    # Refreshes the tables in service mode after the user updates a category:
    for row in ServiceMode.categoryTable.get_children():
        ServiceMode.categoryTable.delete(row)
    for row in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(row)
        retrieveAllCategories()
        placeCanvasFunc(updateItemsCanvas, menuCategoriesTable, 0.14, 0.14)
        showAllCustomiseButtons()
        for row in ServiceMode.itemTable.get_children():
            ServiceMode.itemTable.delete(row)
    else:
        updateItemsDropDownLabel.configure(text='Select a category.')
        updateItemsDropDownLabel.after(1200, lambda: updateItemsDropDownLabel.configure(text='Categories:'))
# A button to call the save changes function:
updateItemsSaveButton = Button(updateItemsCanvas, text='Save', bg=BackEnd.backgroundColour2, command=saveUpdateItemsFunc,
                              fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
updateItemsSaveButton.place(relx=0.9, rely=0.85, anchor='center') # Places the button

# Create a version of the 'save changes' function and binds it to the return key:
def saveUpdateItemsFunc2(event):
    global updateItemsNameVar
    global updateItemsPriceVar
    global dropDownFirstValue1
    global dropDownFirstValue2
    global dropDownFirstValue3
    if dropDownFirstValue1.get() != '' or dropDownFirstValue2.get() != '' or dropDownFirstValue3.get() != '':
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        cursor.execute("""SELECT itemID FROM Items WHERE itemName=(?) AND userID=(?)""", (menuItemsTable.item(selectedMenuItem, 'values')[0], BackEnd.currentUserID,))
        itemID = cursor.fetchone()[0]
        if len(updateItemsNameVar.get()) > 22: # Checks to see if the character limit is exceeded
            updateItemsNameText.configure(text='Maximum 22 Characters.')
            updateItemsNameText.after(800, lambda: updateItemsNameText.configure(text='Name (MAX 22 characters):'))
            conn.commit()
            conn.close()
            return # Ends the function if the character limit is exceeded
        cursor.execute("""UPDATE Items SET itemName=(?), price=(?) WHERE itemID=(?) AND userID=(?)""", (updateItemsNameVar.get(),float(updateItemsPriceVar.get()), itemID, BackEnd.currentUserID,))
        cursor.execute("""SELECT categoryID FROM Categories WHERE (categoryName=(?) OR categoryName=(?) OR categoryName=(?)) AND userID=(?)""", (dropDownFirstValue1.get(), dropDownFirstValue2.get(), dropDownFirstValue3.get(), BackEnd.currentUserID,))
        temp = cursor.fetchall()
        temp1 = []
        countIndex = 0
        while countIndex < 3:
            if countIndex < len(temp):
                temp1.append(temp[countIndex][0])
            else:
                temp1.append('')
            countIndex += 1
        cursor.execute("""UPDATE CategoryItem SET category1=(?), category2=(?), category3=(?) WHERE userID=(?) AND itemID=(?)
                    """, (temp1[0], temp1[1], temp1[2], BackEnd.currentUserID, itemID,))
        conn.commit()
        conn.close()
        for row in menuItemsTable.get_children():
            menuItemsTable.delete(row)
    # Refreshes the tables in service mode after the user updates a category:
    for row in ServiceMode.categoryTable.get_children():
        ServiceMode.categoryTable.delete(row)
    for row in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(row)
        retrieveAllCategories()
        placeCanvasFunc(updateItemsCanvas, menuCategoriesTable, 0.14, 0.14)
        showAllCustomiseButtons()
        for row in ServiceMode.itemTable.get_children():
            ServiceMode.itemTable.delete(row)
    else:
        updateItemsDropDownLabel.configure(text='Select a category.')
        updateItemsDropDownLabel.after(1200, lambda: updateItemsDropDownLabel.configure(text='Categories:'))

updateItemsNameInputBox.bind('<Return>', saveUpdateItemsFunc2) # Binds the function to the return key
updateItemsPriceInputBox.bind('<Return>', saveUpdateItemsFunc2)

# Creates a function that deletes an existing item:
def deleteItemFunc():
    global updateItemsNameVar
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    cursor.execute("""SELECT itemID FROM Items WHERE itemName=(?) AND userID=(?)""",  (menuItemsTable.item(selectedMenuItem, 'values')[0], BackEnd.currentUserID,))
    itemID = cursor.fetchone()[0]
    cursor.execute("""DELETE FROM CategoryItem WHERE itemID=(?) AND userID=(?)""", (itemID, BackEnd.currentUserID,))
    cursor.execute("""DELETE FROM Items WHERE itemName=(?) AND userID=(?)""", (menuItemsTable.item(selectedMenuItem, 'values')[0], BackEnd.currentUserID,))
    conn.commit()
    conn.close()
    for row in menuCategoriesTable.get_children():
        menuCategoriesTable.delete(row)
    for row in menuItemsTable.get_children():
        menuItemsTable.delete(row)
    retrieveAllCategories()
    placeCanvasFunc(updateItemsCanvas, menuCategoriesTable, 0.14, 0.14)
    showAllCustomiseButtons()
    for row in ServiceMode.itemTable.get_children():
        ServiceMode.itemTable.delete(row)

deleteItemButton = Button(updateItemsCanvas, text='Delete Item', bg=BackEnd.backgroundColour2, command=deleteItemFunc,
                              fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
deleteItemButton.place(relx=0.98, rely=0.95, anchor='e') # Places the button)

# ---------------------------------------------------------------------------------------------------
# CREATES CANVASES THAT ALLOW THE USER ADD NEW ITEMS / CATEGORIES:

    # ADD NEW CATEGORY CANVAS:
addCategoryCanvas = Canvas(customiseMenuScreen, background=BackEnd.backgroundColour2, width=1500, height=2000
                           , borderwidth=3, relief='solid')
# A function that displays the add category canvas:
def displayAddCategoryCanvas():
    placeCanvasFunc(menuItemsTable, addCategoryCanvas, 0.54, 0.14)
    hideAllCustomiseButtons()
addCategoryButton = Button(customiseMenuScreen, text='Add New Category', background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                            font=('Helvetica', BackEnd.fontSize-15), command=displayAddCategoryCanvas, borderwidth=3, relief='solid')
addCategoryButton.place(relx=0.265, rely=0.95, anchor='center', relwidth=0.3) # Places the button
addCategoryVar = StringVar()
addCategoryInputBox = Entry(addCategoryCanvas, background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                            font=('Helvetica', BackEnd.fontSize), textvariable=addCategoryVar, borderwidth=3, relief='solid')
addCategoryText = Label(addCategoryCanvas, text=('Name (MAX 22 characters):'), background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                        font=('Helvetica', BackEnd.fontSize))

addCategoryInputBox.place(relx=0.5, rely=0.3, anchor='center') # Place the input box
addCategoryText.place(relx=0.5, rely=0.2, anchor='center') # Place the label

# Creates a function that adds a new category to the user's menu:
def addNewCategoryFunc():
    global addCategoryVar
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    if len(addCategoryVar.get()) > 22: # Checks the character limit is exceeded:
        addCategoryText.configure(text='Maximum 22 Characters.')
        addCategoryText.after(1200, lambda: addCategoryText.configure(text='Name (MAX 22 characters):'))
        conn.commit()
        conn.close()
        return # Ends the function if the character limit is exceeded
    elif len(addCategoryVar.get()) == 0: # Checks to see if the category isn't blank
        conn.commit()
        conn.close()
        return # If it is, end function
     # Checks to see if the category already exists:
    cursor.execute("""SELECT categoryName FROM Categories WHERE userID=(?) AND categoryName=(?)""", (BackEnd.currentUserID, addCategoryVar.get(),))
    if cursor.fetchone(): # If it does, end the function
        addCategoryText.configure(text='Category already exists') # Notifies the user
        addCategoryText.after(1200, lambda: addCategoryText.configure(text='Name (MAX 22 characters):'))
        conn.commit()
        conn.close()
        return
    cursor.execute("""INSERT INTO Categories (userID, categoryName) VALUES ((?), (?))""", (BackEnd.currentUserID, addCategoryVar.get(),))
    conn.commit()
    conn.close()
    for row in menuCategoriesTable.get_children():
        menuCategoriesTable.delete(row)
    for row in menuItemsTable.get_children():
        menuItemsTable.delete(row)
    retrieveAllCategories()
    placeCanvasFunc(addCategoryCanvas, menuItemsTable, 0.54, 0.14)
    showAllCustomiseButtons()
    addCategoryInputBox.delete(0, END)
    for row in ServiceMode.categoryTable.get_children():
        ServiceMode.categoryTable.delete(row)
    if len(ServiceMode.categoryTable.get_children()) > 0: # If the category table is already set:
        pass # Nothing happens
    else: # If the category table isn't set
        ServiceMode.retrieveCategories() # Calls the function that retrieves the saved menu categories

saveNewCategoryButton = Button(addCategoryCanvas, text='Add', bg=BackEnd.backgroundColour2, command=addNewCategoryFunc,
                              fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
saveNewCategoryButton.place(relx=0.5, rely=0.7, anchor='center', relwidth=0.4) # Places the button

# Creates a function that adds a new category to the user's menu and binds it to the return key:
def addNewCategoryFunc2(event):
    global addCategoryVar
    conn = sqlite3.connect('NEAaccountDatabase.db')
    cursor = conn.cursor()
    if len(addCategoryVar.get()) > 22: # Checks the character limit is exceeded:
        addCategoryText.configure(text='Maximum 22 Characters.')
        addCategoryText.after(1200, lambda: addCategoryText.configure(text='Name (MAX 22 characters):'))
        conn.commit()
        conn.close()
        return # Ends the function if the character limit is exceeded
    elif len(addCategoryVar.get()) == 0: # Checks to see if the category isn't blank
        conn.commit()
        conn.close()
        return # If it is, end function
     # Checks to see if the category already exists:
    cursor.execute("""SELECT categoryName FROM Categories WHERE userID=(?) AND categoryName=(?)""", (BackEnd.currentUserID, addCategoryVar.get(),))
    if cursor.fetchone(): # If it does, end the function
        addCategoryText.configure(text='Category already exists') # Notifies the user
        addCategoryText.after(1200, lambda: addCategoryText.configure(text='Name (MAX 22 characters):'))
        conn.commit()
        conn.close()
        return
    cursor.execute("""INSERT INTO Categories (userID, categoryName) VALUES ((?), (?))""", (BackEnd.currentUserID, addCategoryVar.get(),))
    conn.commit()
    conn.close()
    for row in menuCategoriesTable.get_children():
        menuCategoriesTable.delete(row)
    for row in menuItemsTable.get_children():
        menuItemsTable.delete(row)
    retrieveAllCategories()
    placeCanvasFunc(addCategoryCanvas, menuItemsTable, 0.54, 0.14)
    showAllCustomiseButtons()
    addCategoryInputBox.delete(0, END)
    for row in ServiceMode.categoryTable.get_children():
        ServiceMode.categoryTable.delete(row)
    if len(ServiceMode.categoryTable.get_children()) > 0: # If the category table is already set:
        pass # Nothing happens
    else: # If the category table isn't set
        ServiceMode.retrieveCategories() # Calls the function that retrieves the saved menu categories

addCategoryInputBox.bind('<Return>', addNewCategoryFunc2) # Binds the function to the return key

# Creates a function for the user to exit the add new category canvas:
def backNewCategoryFunc():
    for row in menuCategoriesTable.get_children():
        menuCategoriesTable.delete(row)
    for row in menuItemsTable.get_children():
        menuItemsTable.delete(row)
    retrieveAllCategories()
    placeCanvasFunc(addCategoryCanvas, menuItemsTable, 0.54, 0.14)
    showAllCustomiseButtons()
backNewCategoryButton = Button(addCategoryCanvas, text='Back', bg=BackEnd.backgroundColour2, command=backNewCategoryFunc,
                              fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
backNewCategoryButton.place(relx=0.5, rely=0.9, anchor='center', relwidth=0.4) # Places the button
# ------------------------------------------------------------------------------------------------------------
    # ADD NEW ITEM CANVAS:
addItemCanvas = Canvas(customiseMenuScreen, background=BackEnd.backgroundColour2, width=1500, height=2000
                           , borderwidth=3, relief='solid')

# Creates a function that gathers all the categories for the drop down menus on the 'add new item' canvas:
def retrieveCategoriesDropDown2():
        dropDownCategories = []
        dropDownValue1.set('')
        dropDownValue2.set('')
        dropDownValue3.set('')
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        cursor.execute("""SELECT categoryName FROM Categories WHERE userID = (?)""", (BackEnd.currentUserID,))
        temp = cursor.fetchall()
        for item in temp:
            dropDownCategories.append(item[0])
            # Add items drop down menus:
        menu = addItemsDropDown1["menu"]
        menu.delete(0, "end")  # Clear existing options
        menu.add_command(label='-', command=lambda: dropDownValue1.set(''))  # Empty option / Deselect option
        for option in dropDownCategories:
            menu.add_command(label=option, command=lambda opt=option: dropDownValue1.set(opt))  
        menu = addItemsDropDown2["menu"]
        menu.delete(0, "end")  # Clear existing options
        menu.add_command(label='-', command=lambda: dropDownValue2.set(''))  # Empty option / Deselect option
        for option in dropDownCategories:
            menu.add_command(label=option, command=lambda opt=option: dropDownValue2.set(opt))
        menu = addItemsDropDown3["menu"]
        menu.delete(0, "end")  # Clear existing options
        menu.add_command(label='-', command=lambda: dropDownValue3.set(''))  # Empty option / Deselect option
        for option in dropDownCategories:
            menu.add_command(label=option, command=lambda opt=option: dropDownValue3.set(opt))
        addItemsDropDown1.update_idletasks()
        addItemsDropDown2.update_idletasks()
        addItemsDropDown3.update_idletasks()
        conn.commit()
        conn.close()

# A function that displays the add item canvas:
def displayAddItemCanvas():
    placeCanvasFunc(menuCategoriesTable, addItemCanvas, 0.14, 0.14)
    addItemInputBox.delete(0, END)
    addItemPriceInputBox.delete(0, END)
    hideAllCustomiseButtons()
    retrieveCategoriesDropDown2()
addItemButton = Button(customiseMenuScreen, text='Add New Item', background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                            font=('Helvetica', BackEnd.fontSize-15), command=displayAddItemCanvas, borderwidth=3, relief='solid')
addItemButton.place(relx=0.68, rely=0.95, anchor='center', relwidth=0.3) # Places the button

addItemsNameVar = StringVar()
addItemsPriceVar = DoubleVar()
addItemInputBox = Entry(addItemCanvas, background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                            font=('Helvetica', BackEnd.fontSize), textvariable=addItemsNameVar, borderwidth=3, relief='solid')
addItemText = Label(addItemCanvas, text=('Name (MAX 22 characters):'), background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                        font=('Helvetica', BackEnd.fontSize))
addItemPriceInputBox = Entry(addItemCanvas, background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                            font=('Helvetica', BackEnd.fontSize), textvariable=addItemsPriceVar, borderwidth=3, relief='solid')
addItemPriceText = Label(addItemCanvas, text=('Price:'), background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                        font=('Helvetica', BackEnd.fontSize))
addItemInputBox.place(relx=0.5, rely=0.2, anchor='center') # Place the input box
addItemText.place(relx=0.5, rely=0.1, anchor='center') # Place the label
addItemPriceInputBox.place(relx=0.5, rely=0.4, anchor='center') # Places the input box
addItemPriceText.place(relx=0.5, rely=0.3, anchor='center') # Places the label

# Creates drop down menus for the user to select the categories:
dropDownValue1 = StringVar()
dropDownValue2 = StringVar()
dropDownValue3 = StringVar()
    # Drop down table 1
addItemsDropDown1 = OptionMenu(addItemCanvas, dropDownValue1, '')
addItemsDropDown1.configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
addItemsDropDown1.place(relx=0.1, rely=0.6, anchor='w') # Places the drop down menu
addItemsDropDown1['menu'].configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-5),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
    # Drop down table 2
addItemsDropDown2 = OptionMenu(addItemCanvas, dropDownValue2, '')
addItemsDropDown2.configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
addItemsDropDown2.place(relx=0.1, rely=0.75, anchor='w') # Places the drop down menu
addItemsDropDown2['menu'].configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-5),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
    # Drop down table 3
addItemsDropDown3 = OptionMenu(addItemCanvas, dropDownValue3, '')
addItemsDropDown3.configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
addItemsDropDown3.place(relx=0.1, rely=0.9, anchor='w') # Places the drop down menu
addItemsDropDown3['menu'].configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-5),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
addItemsDropDownLabel = Label(addItemCanvas, text='Categories:', background=BackEnd.backgroundColour2, foreground=BackEnd.fontColour,
                             font=('Helvetica', BackEnd.fontSize))
addItemsDropDownLabel.place(relx=0.1, rely=0.5, anchor='w') # Places the label

# Creates a function that adds a new item to the user's menu:
def addNewItemFunc():
    global addItemsNameVar
    global addItemsPriceVar
    try: # Checks if the price is in a valid format (i.e. float / int)
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        if len(addItemsNameVar.get()) > 22: # Checks the character limit is exceeded:
            addItemText.configure(text='Maximum 22 Characters.')
            addItemText.after(1200, lambda: addItemText.configure(text='Name (MAX 22 characters):'))
            conn.commit()
            conn.close()
            return # Ends the function if the character limit is exceeded
        elif len(addItemsNameVar.get()) == 0: # Checks to see if the category isn't blank
            addItemText.configure(text='Enter an item name:')
            addItemText.after(1200, lambda: addItemText.configure(text='Name (MAX 22 characters):'))
            conn.commit()
            conn.close()
            return # If it is, end function
        
        # Checks to see if the item already exists:
        cursor.execute("""SELECT itemName FROM Items WHERE userID=(?) AND itemName=(?)""", (BackEnd.currentUserID, addItemsNameVar.get(),))
        if cursor.fetchone(): # If it does, end the function
            addItemText.configure(text='Item already exists') # Notifies the user
            addItemText.after(1200, lambda: addItemText.configure(text='Name (MAX 22 characters):'))
            conn.commit()
            conn.close()
            return

        # Checks if at least category has been selected:
        if dropDownValue1.get() == '' and dropDownValue2.get() == '' and dropDownValue3.get() == '':
            addItemsDropDownLabel.configure(text='Select a category.')
            addItemsDropDownLabel.after(1200, lambda: addItemsDropDownLabel.configure(text='Categories:'))
            conn.commit()
            conn.close()
            return # Ends function if a category hasn't been selected
            # Inserts the item into the items table:
        cursor.execute("""INSERT INTO Items (userID, itemName, price) VALUES ((?), (?), (?))""", (BackEnd.currentUserID, addItemsNameVar.get(), float(addItemsPriceVar.get()),))
            # Inserts the item and its category into the CategoryItem table:
        cursor.execute("""SELECT itemID FROM Items WHERE userID=(?) ORDER BY itemID DESC LIMIT 1""", (BackEnd.currentUserID,))
        temp = cursor.fetchone()
        itemID = temp[0]
        cursor.execute("""SELECT categoryID FROM Categories WHERE (categoryName=(?) or categoryName=(?) or CategoryName=(?)) AND userID=(?)""",
                       (dropDownValue1.get(), dropDownValue2.get(), dropDownValue3.get(), BackEnd.currentUserID,))
        temp2 = cursor.fetchall()
        temp1 = []
        countIndex = 0
        while countIndex < 3:
            if countIndex < len(temp2):
                temp1.append(temp2[countIndex][0])
            else:
                temp1.append('')
            countIndex += 1
        cursor.execute("""INSERT INTO CategoryItem (userID, itemID, category1, category2, category3) VALUES ((?),(?),(?),(?),(?))""",
                       (BackEnd.currentUserID, itemID, temp1[0], temp1[1], temp1[2],))
        conn.commit()
        conn.close()
        for row in menuCategoriesTable.get_children():
            menuCategoriesTable.delete(row)
        for row in menuItemsTable.get_children():
                menuItemsTable.delete(row)
        retrieveAllCategories()
        placeCanvasFunc(addItemCanvas, menuCategoriesTable, 0.14, 0.14)
        showAllCustomiseButtons()
    except:
        addItemPriceText.configure(text='Invalid input type.') # Notifies the user
        addItemPriceText.after(1200, lambda: addItemPriceText.configure(text='Price:'))  

# Creates a button to save the new item into the menu
saveAddItemButton = Button(addItemCanvas, text='Add', bg=BackEnd.backgroundColour2, command=addNewItemFunc,
                              fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
saveAddItemButton.place(relx=0.9, rely=0.85, anchor='center') # Places the button

# Creates the same functin and binds it to the return key:
# Creates a function that adds a new item to the user's menu:
def addNewItemFunc2(event):
    global addItemsNameVar
    global addItemsPriceVar
    try: # Checks if the price is in a valid format (i.e. float / int)
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        if len(addItemsNameVar.get()) > 22: # Checks the character limit is exceeded:
            addItemText.configure(text='Maximum 22 Characters.')
            addItemText.after(1200, lambda: addItemText.configure(text='Name (MAX 22 characters):'))
            conn.commit()
            conn.close()
            return # Ends the function if the character limit is exceeded
        elif len(addItemsNameVar.get()) == 0: # Checks to see if the category isn't blank
            addItemText.configure(text='Enter an item name:')
            addItemText.after(1200, lambda: addItemText.configure(text='Name (MAX 22 characters):'))
            conn.commit()
            conn.close()
            return # If it is, end function
        
        # Checks to see if the item already exists:
        cursor.execute("""SELECT itemName FROM Items WHERE userID=(?) AND itemName=(?)""", (BackEnd.currentUserID, addItemsNameVar.get(),))
        if cursor.fetchone(): # If it does, end the function
            addItemText.configure(text='Item already exists') # Notifies the user
            addItemText.after(1200, lambda: addItemText.configure(text='Name (MAX 22 characters):'))
            conn.commit()
            conn.close()
            return

        # Checks if at least category has been selected:
        if dropDownValue1.get() == '' and dropDownValue2.get() == '' and dropDownValue3.get() == '':
            addItemsDropDownLabel.configure(text='Select a category.')
            addItemsDropDownLabel.after(1200, lambda: addItemsDropDownLabel.configure(text='Categories:'))
            conn.commit()
            conn.close()
            return # Ends function if a category hasn't been selected
            # Inserts the item into the items table:
        cursor.execute("""INSERT INTO Items (userID, itemName, price) VALUES ((?), (?), (?))""", (BackEnd.currentUserID, addItemsNameVar.get(), float(addItemsPriceVar.get()),))
            # Inserts the item and its category into the CategoryItem table:
        cursor.execute("""SELECT itemID FROM Items WHERE userID=(?) ORDER BY itemID DESC LIMIT 1""", (BackEnd.currentUserID,))
        temp = cursor.fetchone()
        itemID = temp[0]
        cursor.execute("""SELECT categoryID FROM Categories WHERE (categoryName=(?) or categoryName=(?) or CategoryName=(?)) AND userID=(?)""",
                       (dropDownValue1.get(), dropDownValue2.get(), dropDownValue3.get(), BackEnd.currentUserID,))
        temp2 = cursor.fetchall()
        temp1 = []
        countIndex = 0
        while countIndex < 3:
            if countIndex < len(temp2):
                temp1.append(temp2[countIndex][0])
            else:
                temp1.append('')
            countIndex += 1
        cursor.execute("""INSERT INTO CategoryItem (userID, itemID, category1, category2, category3) VALUES ((?),(?),(?),(?),(?))""",
                       (BackEnd.currentUserID, itemID, temp1[0], temp1[1], temp1[2],))
        conn.commit()
        conn.close()
        for row in menuCategoriesTable.get_children():
            menuCategoriesTable.delete(row)
        for row in menuItemsTable.get_children():
                menuItemsTable.delete(row)
        retrieveAllCategories()
        placeCanvasFunc(addItemCanvas, menuCategoriesTable, 0.14, 0.14)
        showAllCustomiseButtons()
    except:
        addItemPriceText.configure(text='Invalid input type.') # Notifies the user
        addItemPriceText.after(1200, lambda: addItemPriceText.configure(text='Price:'))  

addItemInputBox.bind('<Return>', addNewItemFunc2) # Binds the function to the return key
addItemPriceInputBox.bind('<Return>', addNewItemFunc2)

# Creates a function for the user to exit the add new item canvas:
def backNewItemFunc():
    for row in menuCategoriesTable.get_children():
        menuCategoriesTable.delete(row)
    for row in menuItemsTable.get_children():
        menuItemsTable.delete(row)
    retrieveAllCategories()
    placeCanvasFunc(addItemCanvas, menuCategoriesTable, 0.14, 0.14)
    showAllCustomiseButtons()

backNewItemButton = Button(addItemCanvas, text='Back', bg=BackEnd.backgroundColour2, command=backNewItemFunc,
                              fg=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-15), borderwidth=3, relief='solid')
backNewItemButton.place(relx=0.95, rely=0.95, anchor='e') # Places the button

# --------------------------------------------------------------------------------------------------------------

# Creates a function to exit the screen
def exitCustomisationMode(previous, next):
    # Clear the tables:
    for row in menuCategoriesTable.get_children():
        menuCategoriesTable.delete(row)
    for row in menuItemsTable.get_children():
        menuItemsTable.delete(row)
    previous.pack_forget() # Hides the previous screen
    next.pack(fill='both', expand=True) # Displays the next screen
    next.focus_set() # Sets focus on the next screen
    BackEnd.currentScreen = next # Updates the current screen variable
        # Clears all canvases
    variables = [w for w in customiseMenuScreen.winfo_children() if isinstance(w, Canvas)]
    for variable in variables:
          variable.place_forget()
    variables = [w for w in customiseMenuScreen.winfo_children() if isinstance(w, Entry)]
    for variable in variables:
          variable.delete(0, END)
    variables = [w for w in addItemCanvas.winfo_children() if isinstance(w, Entry)]
    for variable in variables:
          variable.delete(0, END)
    variables = [w for w in updateItemsCanvas.winfo_children() if isinstance(w, Entry)]
    for variable in variables:
          variable.delete(0, END)
    variables = [w for w in addCategoryCanvas.winfo_children() if isinstance(w, Entry)]
    for variable in variables:
          variable.delete(0, END)
    variables = [w for w in updateCategoryCanvas.winfo_children() if isinstance(w, Entry)]
    for variable in variables:
          variable.delete(0, END)
    variables = [w for w in customiseMenuScreen.winfo_children() if isinstance(w, OptionMenu)]
    for variable in variables:
        menu = variable['menu']
        menu.delete(0 , END)
    menuCategoriesTable.place(relx=0.14, rely=0.14, anchor='nw', relheight=0.65) # Replaces the two tables
    menuItemsTable.place(relx=0.54, rely=0.14, anchor='nw', relheight=0.65)
    showAllCustomiseButtons()
    

exitCustomiseMenuButton = Button(customiseMenuScreen, text='↩ Back', bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                     font=('Helvetica', BackEnd.fontSize-10), command=lambda: exitCustomisationMode(customiseMenuScreen, customisationMainMenuScreen), borderwidth=3, relief='solid')
exitCustomiseMenuButton.place(relx=0.05,rely=0.95,anchor="center") # Places the exit button

# -------------------------------------------------------------------------------------------------------------
# CREATES SCROLLBARS FOR EACH TABLE:

# Creates a scroll bar for the category table:
# Creates a style object for the scroll bars
customisationStyle.configure("Vertical.TScrollbar",
                troughcolor=BackEnd.backgroundColour1,  # Background of the scrollbar track
                background=BackEnd.backgroundColour2,  # Scrollbar color
                bordercolor='Black',  # Border color
                arrowcolor=BackEnd.fontColour,  # Arrows color
                gripcount=0,  # No grip lines inside the scrollbar
                borderwidth=3, # Sets border width of the scrollbars
                relief="solid", # Flat style
                width=40)  # Sets width of the scrollbars

# Create a vertical scrollbar (LEFT side of menu categories)
menuCategoriesTableScrollbar = ttk.Scrollbar(customiseMenuScreen, orient="vertical", command=menuCategoriesTable.yview)
menuCategoriesTable.configure(yscrollcommand=menuCategoriesTableScrollbar.set)

# Place the scrollbar to the LEFT of the menu categories
menuCategoriesTableScrollbar.place(relx=0.12, rely=0.14, anchor='nw', relheight=0.65)  # Adjust width for a bigger scrollbar

# Create a vertical scrollbar (LEFT side of menu items Table)
menuItemsTableScrollbar = ttk.Scrollbar(customiseMenuScreen, orient="vertical", command=menuItemsTable.yview)
menuItemsTable.configure(yscrollcommand=menuItemsTableScrollbar.set)

# Place the scrollbar to the LEFT of the menu items
menuItemsTableScrollbar.place(relx=0.52, rely=0.14, anchor='nw', relheight=0.65)  # Adjust width for a bigger scrollbar

# ------------------------------------------------------------------------------------------------------------------------

# IMPLEMENTS SEARCH OPTION:
    # Creates a search option menu for categories:
searchCategories = StringVar()
searchCategories.set('A-Z')

searchCategoriesDropDown = OptionMenu(customiseMenuScreen, searchCategories, 'A-Z', 'Z-A', 'Old-New', 'New-Old' )
searchCategoriesDropDown.configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
searchCategoriesDropDown.place(relx=0.14, rely=0.05, anchor='nw') # Places the drop down menu
searchCategoriesDropDown['menu'].configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-5),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)

# Creates an 'ORDER BY' function for the user to search the categories:

def orderCategoriesSearch(method):
    global searchCategories
    for row in menuCategoriesTable.get_children():
        menuCategoriesTable.delete(row)
    for row in menuItemsTable.get_children():
        menuItemsTable.delete(row)
    if BackEnd.currentUserID > -1: # If there is an account logged in:
        allCategories = []
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        if method == 'A-Z':
            cursor.execute("""SELECT categoryName FROM Categories WHERE userID = (?) ORDER BY categoryName ASC""", (BackEnd.currentUserID,))
        elif method == 'Z-A':
            cursor.execute("""SELECT categoryName FROM Categories WHERE userID = (?) ORDER BY categoryName DESC""", (BackEnd.currentUserID,))
        elif method == 'Old-New':
            cursor.execute("""SELECT categoryName FROM Categories WHERE userID = (?) ORDER BY categoryID ASC""", (BackEnd.currentUserID,))
        elif method == 'New-Old':
            cursor.execute("""SELECT categoryName FROM Categories WHERE userID = (?) ORDER BY categoryID DESC""", (BackEnd.currentUserID,))
        for i in cursor.fetchall():
            allCategories.append(i[0],)
        for category in range(len(allCategories)):
            menuCategoriesTable.insert(parent='', values=(allCategories[category],), index='end')
        conn.commit()
        conn.close()

# Creates a button for the user to confirm their search:
searchCategoriesButton = Button(customiseMenuScreen,text='🔎' ,bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                font=('Helvetica', BackEnd.fontSize), command=lambda: orderCategoriesSearch(searchCategories.get()))
searchCategoriesButton.place(relx=0.3, rely=0.08, anchor='w') # Places the button

    # Creates a search option menu for items:
searchItems = StringVar()
searchItems.set('A-Z')

searchItemsDropDown = OptionMenu(customiseMenuScreen, searchItems, 'A-Z', 'Z-A', 'Old-New', 'New-Old' )
searchItemsDropDown.configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)
searchItemsDropDown.place(relx=0.54, rely=0.05, anchor='nw') # Places the drop down menu
searchItemsDropDown['menu'].configure(background=BackEnd.backgroundColour1, foreground=BackEnd.fontColour, font=('Helvetica', BackEnd.fontSize-5),
                              activebackground=BackEnd.backgroundColour2, activeforeground=BackEnd.fontColour)

# Creates an 'ORDER BY' function for the user to search the items:
def orderItemsSearch(method):
    global searchItems
    for row in menuItemsTable.get_children():
        menuItemsTable.delete(row)
    if BackEnd.currentUserID > -1: # If there is an account logged in:
        allItems = []
        conn = sqlite3.connect('NEAaccountDatabase.db')
        cursor = conn.cursor()
        if method == 'A-Z':
            cursor.execute("""SELECT categoryID FROM Categories WHERE categoryName=(?) AND userID=(?)""",(menuCategoriesTable.item(menuCategoriesTable.selection()[0], 'values')[0], BackEnd.currentUserID,))
            categoryID = cursor.fetchone()[0]
            cursor.execute("""SELECT itemID FROM CategoryItem WHERE (category1=(?) OR category2=(?) OR category3=(?)) AND userID=(?) ORDER BY itemID ASC""", (categoryID, categoryID, categoryID, BackEnd.currentUserID,))
            itemID = cursor.fetchall()
            temp = []
            for item in itemID:
                cursor.execute("""SELECT itemName FROM Items WHERE itemID=(?) AND userID = (?) ORDER BY itemName ASC""", (item[0], BackEnd.currentUserID,))
                temp.append(cursor.fetchone()[0])
        elif method == 'Z-A':
             cursor.execute("""SELECT categoryID FROM Categories WHERE categoryName=(?) AND userID=(?)""",(menuCategoriesTable.item(menuCategoriesTable.selection()[0], 'values')[0], BackEnd.currentUserID,))
             categoryID = cursor.fetchone()[0]
             cursor.execute("""SELECT itemID FROM CategoryItem WHERE (category1=(?) OR category2=(?) OR category3=(?)) AND userID=(?) ORDER BY itemID DESC""", (categoryID, categoryID, categoryID, BackEnd.currentUserID,))
             itemID = cursor.fetchall()
             temp = []
             for item in itemID:
                    cursor.execute("""SELECT itemName FROM Items WHERE itemID=(?) AND userID = (?) ORDER BY itemName DESC""", (item[0], BackEnd.currentUserID,))
                    temp.append(cursor.fetchone()[0])
        for item in range(len(temp)):
            menuItemsTable.insert(parent='', values=(temp[item],), index='end')
        conn.commit()
        conn.close()

# Creates a button for the user to confirm their search:
searchItemsButton = Button(customiseMenuScreen,text='🔎' ,bg=BackEnd.backgroundColour2, fg=BackEnd.fontColour,
                                font=('Helvetica', BackEnd.fontSize), command=lambda: orderItemsSearch(searchItems.get()))
searchItemsButton.place(relx=0.73, rely=0.08, anchor='w') # Places the button