# Roof Estimate Manager - Final Sprint GUI
# A window for the Roof Estimate app: same engine (estimate_logic.py + estimate_store.py),
# new face. The window only talks to the user; all the math and checking still happens
# in estimate_logic.py, and all the file work still happens in estimate_store.py.
# Look: embossed slate and copper window; the typing boxes are carved into the surface
# with a sunken edge, and the copper buttons are raised with a chunky 3D edge.


import tkinter as tk    # IMPORT - brings in the window tools; tk is the short name used for every window part below
from tkinter import messagebox    # IMPORT - brings in the small pop-up message boxes

from estimate_logic import calculate_area, calculate_squares, calculate_total   # IMPORT - brings in the math functions
from estimate_logic import calculate_area_with_waste, roof_price_per_square, siding_price_per_square, pick_price_per_square   # IMPORT - brings in the pricing functions
from estimate_logic import is_valid_name, is_valid_address, is_valid_phone, is_valid_measurement    # IMPORT - brings in the checking functions
from estimate_logic import is_valid_status, make_estimate, set_status, STATUSES    # IMPORT - brings in the record and status functions and the stages list
from estimate_logic import search_by_name, filter_by_status, sort_by_total, sort_by_name, update_customer_info    # IMPORT - brings in the manage functions
from estimate_store import EstimateStore          # IMPORT - brings in the store class


SLATE = "#2f3542"         # VARIABLE - slate color, the window background; the same slate as the first window version
DARK_SLATE = "#22262f"    # VARIABLE - darker slate, for the boxes inside the window
COPPER = "#b87333"        # VARIABLE - copper color, for the buttons and the title; the same copper as the first window version
BLACK = SLATE             # VARIABLE - the window background; the name BLACK stayed so the lines below did not all have to change
CHARCOAL = DARK_SLATE     # VARIABLE - the boxes inside the window; the name CHARCOAL stayed for the same reason
GOLD = COPPER             # VARIABLE - the button color; the name GOLD stayed for the same reason
TITLE_COLOR = COPPER      # VARIABLE - the big title at the top is copper, like the buttons
LIGHT_TEXT = "#f1f2f6"     # VARIABLE - near-white, for text on the dark background
ENTRY_BG = "#1a1d24"       # VARIABLE - darker than the boxes around it, so the typing boxes look carved into the surface


store = EstimateStore("estimates.json")    # VARIABLE = OBJECT - the store that looks after the saved estimates file
estimates = store.load()    # VARIABLE = LIST - the saved estimates, read by the store
current_view = estimates    # VARIABLE = LIST - the estimates the list box is showing right now; a search or sort changes the view, not the saved list


def refresh_list(view=None):    # FUNCTION - fills the list box with estimates; shows the full saved list when no view is handed in
    global current_view    # GLOBAL - this function changes the current_view variable that lives outside it
    if view is None:    # IF - no view was handed in
        view = estimates    # VARIABLE - the view becomes the full saved list
    current_view = view    # VARIABLE - remembers what the list box is showing, so a click picks the right estimate
    list_box.delete(0, tk.END)    # delete() FUNCTION - clears the list box before filling it again
    number = 1    # VARIABLE - counts the estimates as the list fills
    for estimate in view:    # LOOP - goes through each estimate in the view, one at a time
        line = str(number) + ". " + estimate["name"] + "  -  $" + str(estimate["total"]) + "  -  " + estimate.get("status", "Draft")    # VARIABLE = STRING - one line of the list: number, name, total, status
        list_box.insert(tk.END, line)    # insert() FUNCTION - adds the line to the end of the list box
        number = number + 1    # VARIABLE = CALCULATION - moves the counter to the next number


def selected_estimate():    # FUNCTION - works out which estimate he clicked in the list box
    picked = list_box.curselection()    # VARIABLE = TUPLE - the spots he clicked; empty when he clicked nothing
    if len(picked) == 0:    # IF - nothing is picked
        return None    # RETURN - None means no estimate picked
    return current_view[picked[0]]    # RETURN - the estimate at the picked spot in the view the list box is showing


def show_details(estimate):    # FUNCTION - writes the full details of one estimate into the details box
    details_box.delete("1.0", tk.END)    # delete() FUNCTION - clears the details box before writing
    details_box.insert(tk.END, "Name: " + str(estimate.get("name", "Not saved")) + "\n")    # insert() FUNCTION - writes one line; get() shows Not saved for old estimates missing a part
    details_box.insert(tk.END, "Address: " + str(estimate.get("address", "Not saved")) + "\n")    # insert() FUNCTION - writes the address line
    details_box.insert(tk.END, "Phone: " + str(estimate.get("phone", "Not saved")) + "\n")    # insert() FUNCTION - writes the phone line
    details_box.insert(tk.END, "Length: " + str(estimate.get("length", "Not saved")) + " feet\n")    # insert() FUNCTION - writes the length line
    details_box.insert(tk.END, "Width: " + str(estimate.get("width", "Not saved")) + " feet\n")    # insert() FUNCTION - writes the width line
    details_box.insert(tk.END, "Area: " + str(estimate.get("area", "Not saved")) + " sq ft\n")    # insert() FUNCTION - writes the area line
    details_box.insert(tk.END, "Total area with waste: " + str(estimate.get("area_with_waste", "Not saved")) + " sq ft\n")    # insert() FUNCTION - writes the total area line, with the 10 percent waste added; old estimates have none saved
    details_box.insert(tk.END, "Squares: " + str(estimate.get("squares", "Not saved")) + "\n")    # insert() FUNCTION - writes the squares line
    details_box.insert(tk.END, "Job type: " + str(estimate.get("job_type", "Not saved")) + "\n")    # insert() FUNCTION - writes the job type line; old estimates from before the pricing sprint have none saved
    details_box.insert(tk.END, "Price per square: $" + str(estimate.get("price_per_square", "Not saved")) + "\n")    # insert() FUNCTION - writes the charge per square line; old estimates have none saved
    details_box.insert(tk.END, "Total: $" + str(estimate.get("total", "Not saved")) + "\n")    # insert() FUNCTION - writes the total line
    details_box.insert(tk.END, "Status: " + str(estimate.get("status", "Draft")) + "\n")    # insert() FUNCTION - writes the status line


def price_it():    # FUNCTION - reads the form, checks it, works out the price, and shows the breakdown; runs when Calculate is clicked
    customer_name = name_entry.get()    # VARIABLE = get() FUNCTION - reads what he typed in the name box
    if is_valid_name(customer_name) == False:    # IF - the name box is empty
        messagebox.showerror("Error", "Customer name cannot be empty.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here; nothing is priced with a bad form

    address = address_entry.get()    # VARIABLE = get() FUNCTION - reads what he typed in the address box
    if is_valid_address(address) == False:    # IF - the address box is empty
        messagebox.showerror("Error", "Customer address cannot be empty.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here

    phone = phone_entry.get()    # VARIABLE = get() FUNCTION - reads what he typed in the phone box
    if is_valid_phone(phone) == False:    # IF - the phone box is empty
        messagebox.showerror("Error", "Customer phone cannot be empty.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here

    try:    # TRY - try to read the length as a number
        length = float(length_entry.get())    # VARIABLE = float() FUNCTION changes the typing to a decimal number
    except ValueError:    # EXCEPT - runs only if the typing was not a number
        messagebox.showerror("Error", "Roof length must be a number only, like 40.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here

    if is_valid_measurement(length) == False:    # IF - the length is 0 or less
        messagebox.showerror("Error", "Roof length must be more than 0.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here

    try:    # TRY - try to read the width as a number
        width = float(width_entry.get())    # VARIABLE = float() FUNCTION changes the typing to a decimal number
    except ValueError:    # EXCEPT - runs only if the typing was not a number
        messagebox.showerror("Error", "Roof width must be a number only, like 50.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here

    if is_valid_measurement(width) == False:    # IF - the width is 0 or less
        messagebox.showerror("Error", "Roof width must be more than 0.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here

    area = calculate_area(length, width)    # VARIABLE = CALCULATION - the logic function times length by width
    area_with_waste = calculate_area_with_waste(area)    # VARIABLE = CALCULATION - the logic function adds the 10 percent waste to the area
    squares = calculate_squares(area_with_waste)    # VARIABLE = CALCULATION - the logic function divides the total area with waste by 100
    job_type = job_type_var.get()    # VARIABLE = get() FUNCTION - reads the job type he picked: Roof or Siding

    if job_type == "Roof":    # IF - a roofing job is charged per square by its roof type; the charge covers material, plywood, and labor
        price_per_square = roof_price_per_square(roof_type_var.get(), plywood_var.get())    # VARIABLE = CALCULATION - the charge for one square of the roof type he picked
    else:    # ELSE - a siding job is charged per square by height and insulation
        price_per_square = siding_price_per_square(floors_var.get(), insulation_var.get())    # VARIABLE = CALCULATION - the siding charge for one square; a tall house rate already includes the difficult things

    price_per_square = pick_price_per_square(price_per_square, price_entry.get())    # VARIABLE = CALCULATION - his own typed price wins; an empty box keeps the standard price

    if price_per_square == 0:    # IF - the typed price was not a usable number
        messagebox.showerror("Error", "The price per square must be a number bigger than 0.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here

    total = calculate_total(squares, price_per_square)    # VARIABLE = CALCULATION - squares times the charge per square

    result = {}    # VARIABLE = DICTIONARY - holds the priced job so Save can build the record without reading the form again
    result["name"] = customer_name    # VARIABLE - the customer name
    result["address"] = address    # VARIABLE - the customer address
    result["phone"] = phone    # VARIABLE - the customer phone
    result["length"] = length    # VARIABLE - the roof length
    result["width"] = width    # VARIABLE - the roof width
    result["area"] = area    # VARIABLE - the roof area
    result["area_with_waste"] = area_with_waste    # VARIABLE - the total area with the 10 percent waste added
    result["squares"] = squares    # VARIABLE - the squares
    result["job_type"] = job_type    # VARIABLE - Roof or Siding
    result["price_per_square"] = price_per_square    # VARIABLE - the charge for one square
    result["total"] = total    # VARIABLE - the total price
    priced_job.clear()    # clear() FUNCTION - empties the holding dictionary before the new job goes in
    priced_job.update(result)    # update() FUNCTION - copies the priced job into the holding dictionary

    result_box.delete("1.0", tk.END)    # delete() FUNCTION - clears the result box before writing
    result_box.insert(tk.END, "Area: " + str(area) + " sq ft\n")    # insert() FUNCTION - writes the area line
    result_box.insert(tk.END, "Total area with waste: " + str(area_with_waste) + " sq ft\n")    # insert() FUNCTION - writes the total area line, with the 10 percent waste added
    result_box.insert(tk.END, "Squares: " + str(squares) + "\n")    # insert() FUNCTION - writes the squares line
    result_box.insert(tk.END, "Price per square: $" + str(price_per_square) + "\n")    # insert() FUNCTION - writes the charge per square line
    result_box.insert(tk.END, "TOTAL: $" + str(total) + "\n")    # insert() FUNCTION - writes the total line
    result_box.insert(tk.END, "\nClick Save Estimate to keep this job.\n")    # insert() FUNCTION - writes the next-step line


def save_it():    # FUNCTION - saves the priced job as a new estimate; runs when Save Estimate is clicked
    if len(priced_job) == 0:    # IF - nothing has been priced yet; len() counts the holding dictionary
        messagebox.showerror("Error", "Click Calculate Price first, then Save.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here
    new_estimate = make_estimate(priced_job["name"], priced_job["address"], priced_job["phone"], priced_job["length"], priced_job["width"], priced_job["area"], priced_job["area_with_waste"], priced_job["squares"], priced_job["job_type"], priced_job["price_per_square"], priced_job["total"])    # VARIABLE = DICTIONARY - the logic function builds one estimate record, starting as Draft
    estimates.append(new_estimate)    # append() FUNCTION - adds the new estimate to the saved list
    store.save(estimates)    # FUNCTION CALL - the store writes the list into the file
    priced_job.clear()    # clear() FUNCTION - empties the holding dictionary so the same job is not saved twice
    refresh_list()    # FUNCTION CALL - shows the full list with the new estimate in it
    messagebox.showinfo("Saved", "The estimate was saved as Draft.")    # showinfo() FUNCTION - pops up the confirmation message


def view_it():    # FUNCTION - shows the details of the clicked estimate; runs when View Details is clicked and when a list line is double-clicked
    estimate = selected_estimate()    # VARIABLE = DICTIONARY or None - the estimate he clicked
    if estimate is None:    # IF - he clicked the button without picking a line
        messagebox.showerror("Error", "Click an estimate in the list first.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here
    show_details(estimate)    # FUNCTION CALL - writes the details into the details box


def status_it():    # FUNCTION - changes the status of the clicked estimate; runs when Change Status is clicked
    estimate = selected_estimate()    # VARIABLE = DICTIONARY or None - the estimate he clicked
    if estimate is None:    # IF - nothing is picked
        messagebox.showerror("Error", "Click an estimate in the list first.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here
    if set_status(estimate, status_var.get()) == False:    # IF - the logic function refused the word; the menu only holds real stages, so this is a safety net
        messagebox.showerror("Error", "That is not a real stage.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here
    store.save(estimates)    # FUNCTION CALL - the store writes the list with the new status into the file
    refresh_list()    # FUNCTION CALL - shows the list with the new status in it
    show_details(estimate)    # FUNCTION CALL - shows the updated estimate in the details box


def search_it():    # FUNCTION - shows only the estimates whose name matches the search box; runs when Search is clicked
    word = search_entry.get()    # VARIABLE = get() FUNCTION - reads what he typed in the search box
    results = search_by_name(estimates, word)    # VARIABLE = LIST - the logic function finds the matches
    refresh_list(results)    # FUNCTION CALL - the list box shows only the matches
    if len(results) == 0:    # IF - nothing matched; len() counts the results
        messagebox.showinfo("Search", "No estimates match that name.")    # showinfo() FUNCTION - pops up the message


def show_all_it():    # FUNCTION - brings back the full saved list; runs when Show All is clicked
    refresh_list()    # FUNCTION CALL - the list box shows the full saved list again


def sort_total_it():    # FUNCTION - shows the list sorted by total price; runs when Sort by Total is clicked
    refresh_list(sort_by_total(estimates))    # FUNCTION CALL - the logic function sorts, then the list box shows that order; the saved list itself is not changed


def sort_name_it():    # FUNCTION - shows the list sorted A to Z by name; runs when Sort by Name is clicked
    refresh_list(sort_by_name(estimates))    # FUNCTION CALL - the logic function sorts, then the list box shows that order


def filter_it():    # FUNCTION - shows only the estimates in the stage picked next to the button; runs when Filter by Status is clicked
    results = filter_by_status(estimates, status_var.get())    # VARIABLE = LIST - the logic function finds the estimates in that stage
    refresh_list(results)    # FUNCTION CALL - the list box shows only that stage
    if len(results) == 0:    # IF - no estimate is in that stage; len() counts the results
        messagebox.showinfo("Filter", "No estimates are in that stage.")    # showinfo() FUNCTION - pops up the message


def edit_it():    # FUNCTION - replaces the clicked estimate's customer info with what is typed in the form boxes; runs when Edit Customer Info is clicked
    estimate = selected_estimate()    # VARIABLE = DICTIONARY or None - the estimate he clicked
    if estimate is None:    # IF - nothing is picked
        messagebox.showerror("Error", "Click an estimate in the list first.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here
    if update_customer_info(estimate, name_entry.get(), address_entry.get(), phone_entry.get()) == False:    # IF - the logic function refused because a form box is empty
        messagebox.showerror("Error", "Name, address, and phone cannot be empty. Type the new info in the form boxes first.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here
    store.save(estimates)    # FUNCTION CALL - the store writes the list with the new info into the file
    refresh_list()    # FUNCTION CALL - shows the full list with the change in it
    show_details(estimate)    # FUNCTION CALL - shows the updated estimate in the details box


def delete_it():    # FUNCTION - deletes the clicked estimate after he confirms; runs when Delete is clicked
    estimate = selected_estimate()    # VARIABLE = DICTIONARY or None - the estimate he clicked
    if estimate is None:    # IF - nothing is picked
        messagebox.showerror("Error", "Click an estimate in the list first.")    # showerror() FUNCTION - pops up the error message
        return    # RETURN - stops here
    sure = messagebox.askyesno("Delete", "Delete the estimate for " + estimate["name"] + "? This cannot be undone.")    # VARIABLE = askyesno() FUNCTION - pops up a yes/no box and hands back True or False
    if sure == False:    # IF - he clicked No
        return    # RETURN - stops here; nothing is deleted
    estimates.remove(estimate)    # remove() FUNCTION - takes that exact estimate out of the saved list
    store.save(estimates)    # FUNCTION CALL - the store writes the list without it into the file
    refresh_list()    # FUNCTION CALL - shows the list with the estimate gone
    details_box.delete("1.0", tk.END)    # delete() FUNCTION - clears the details box because the estimate it showed is gone


def job_type_changed(*args):    # FUNCTION - shows the boxes for the job type he picked and hides the others; runs by itself when the job type menu changes
    if job_type_var.get() == "Roof":    # IF - a roofing job needs the roof type boxes
        roof_frame.pack(fill="x", pady=2)    # pack() FUNCTION - shows the roof boxes
        siding_frame.pack_forget()    # pack_forget() FUNCTION - hides the siding boxes
    else:    # ELSE - a siding job needs the floors and insulation boxes
        siding_frame.pack(fill="x", pady=2)    # pack() FUNCTION - shows the siding boxes
        roof_frame.pack_forget()    # pack_forget() FUNCTION - hides the roof boxes


priced_job = {}    # VARIABLE = DICTIONARY - holds the last priced job between the Calculate click and the Save click; empty means nothing is priced


def make_button(parent, text, command):    # FUNCTION - builds one raised button in the app style, so every button looks the same embossed 3D way
    button = tk.Button(parent, text=text, command=command, bg=GOLD, fg="white", activebackground="#8f5a24", activeforeground="white", font=("Arial", 11, "bold"), relief="raised", borderwidth=4, padx=8, pady=4)    # VARIABLE = Button WIDGET - copper face, white bold words, raised edge 4 wide: the embossed 3D look
    return button    # RETURN - hands the button back so the caller can place it


def on_double_click(event):    # FUNCTION - runs when he double-clicks a line in the list box; event is the click report tkinter hands over
    view_it()    # FUNCTION CALL - shows the details of the clicked estimate


window = tk.Tk()    # VARIABLE = Tk() OBJECT - the main window of the app
window.title("Roof Estimate Manager")    # title() FUNCTION - puts the app name in the window bar
window.geometry("1120x680")    # geometry() FUNCTION - sets the window size in pixels: wide enough for the form and the list side by side
window.configure(bg=BLACK)    # configure() FUNCTION - paints the window matte black

header = tk.Label(window, text="ROOF ESTIMATE MANAGER", bg=BLACK, fg=TITLE_COLOR, font=("Arial", 20, "bold"))    # VARIABLE = Label WIDGET - the big copper title at the top
header.pack(pady=10)    # pack() FUNCTION - places the title at the top of the window

body = tk.Frame(window, bg=BLACK)    # VARIABLE = Frame WIDGET - holds the form on the left and the list on the right
body.pack(fill="both", expand=True, padx=10, pady=5)    # pack() FUNCTION - the body fills the rest of the window

form_frame = tk.Frame(body, bg=CHARCOAL, padx=12, pady=12, relief="raised", borderwidth=3)    # VARIABLE = Frame WIDGET - the New Estimate box on the left, with a raised edge
form_frame.pack(side="left", fill="y")    # pack() FUNCTION - places the form on the left side

form_title = tk.Label(form_frame, text="New Estimate", bg=CHARCOAL, fg=LIGHT_TEXT, font=("Arial", 14, "bold"))    # VARIABLE = Label WIDGET - the form box title
form_title.pack(anchor="w", pady=4)    # pack() FUNCTION - places the title at the top of the form, lined up left


def form_row(label_text):    # FUNCTION - builds one labelled typing row in the form and hands back its entry box
    row = tk.Frame(form_frame, bg=CHARCOAL)    # VARIABLE = Frame WIDGET - one row of the form
    row.pack(fill="x", pady=2)    # pack() FUNCTION - the row stretches across the form
    label = tk.Label(row, text=label_text, bg=CHARCOAL, fg=LIGHT_TEXT, font=("Arial", 11), width=18, anchor="w")    # VARIABLE = Label WIDGET - the words that say what the box is for
    label.pack(side="left")    # pack() FUNCTION - the label sits on the left of the row
    entry = tk.Entry(row, bg=ENTRY_BG, fg=LIGHT_TEXT, insertbackground=LIGHT_TEXT, font=("Arial", 11), width=24, relief="sunken", borderwidth=3)    # VARIABLE = Entry WIDGET - the typing box, with a sunken edge so it looks carved into the surface
    entry.pack(side="left")    # pack() FUNCTION - the typing box sits next to its label
    return entry    # RETURN - hands the entry box back so its words can be read later


name_entry = form_row("Customer name")    # VARIABLE = Entry WIDGET - the name typing box
address_entry = form_row("Customer address")    # VARIABLE = Entry WIDGET - the address typing box
phone_entry = form_row("Customer phone")    # VARIABLE = Entry WIDGET - the phone typing box
length_entry = form_row("Roof length (feet)")    # VARIABLE = Entry WIDGET - the length typing box
width_entry = form_row("Roof width (feet)")    # VARIABLE = Entry WIDGET - the width typing box
price_entry = form_row("Price per square (optional)")    # VARIABLE = Entry WIDGET - his own price per square typing box; empty means the standard price from his list is used

job_row = tk.Frame(form_frame, bg=CHARCOAL)    # VARIABLE = Frame WIDGET - the job type row
job_row.pack(fill="x", pady=2)    # pack() FUNCTION - places the row in the form
job_label = tk.Label(job_row, text="Job type", bg=CHARCOAL, fg=LIGHT_TEXT, font=("Arial", 11), width=18, anchor="w")    # VARIABLE = Label WIDGET - says what the menu is for
job_label.pack(side="left")    # pack() FUNCTION - the label sits on the left of the row
job_type_var = tk.StringVar(value="Roof")    # VARIABLE = StringVar OBJECT - holds the job type he picked; starts on Roof
job_menu = tk.OptionMenu(job_row, job_type_var, "Roof", "Siding")    # VARIABLE = OptionMenu WIDGET - the drop-down with the two job types
job_menu.configure(font=("Arial", 11), bg=ENTRY_BG, fg=LIGHT_TEXT, activebackground=ENTRY_BG, activeforeground=LIGHT_TEXT)    # configure() FUNCTION - styles the menu like the typing boxes
job_menu.pack(side="left")    # pack() FUNCTION - the menu sits next to its label
job_type_var.trace_add("write", job_type_changed)    # trace_add() FUNCTION - tells the window to run job_type_changed by itself whenever the pick changes

roof_frame = tk.Frame(form_frame, bg=CHARCOAL)    # VARIABLE = Frame WIDGET - the boxes only a roofing job needs; job_type_changed shows or hides this whole frame at once
roof_frame.pack(fill="x", pady=2)    # pack() FUNCTION - places the roof boxes in the form
roof_type_row = tk.Frame(roof_frame, bg=CHARCOAL)    # VARIABLE = Frame WIDGET - the roof type row, inside the roof boxes so it hides and shows together with them
roof_type_row.pack(fill="x", pady=2)    # pack() FUNCTION - places the row in the form
roof_type_label = tk.Label(roof_type_row, text="Roof type", bg=CHARCOAL, fg=LIGHT_TEXT, font=("Arial", 11), width=18, anchor="w")    # VARIABLE = Label WIDGET - says what the menu is for
roof_type_label.pack(side="left")    # pack() FUNCTION - the label sits on the left
roof_type_var = tk.StringVar(value="Walk-on")    # VARIABLE = StringVar OBJECT - holds the roof type he picked; starts on Walk-on
roof_type_menu = tk.OptionMenu(roof_type_row, roof_type_var, "Walk-on", "Slider", "Steep")    # VARIABLE = OptionMenu WIDGET - the drop-down with the three roof types
roof_type_menu.configure(font=("Arial", 11), bg=ENTRY_BG, fg=LIGHT_TEXT, activebackground=ENTRY_BG, activeforeground=LIGHT_TEXT)    # configure() FUNCTION - styles the menu like the typing boxes
roof_type_menu.pack(side="left")    # pack() FUNCTION - the menu sits next to its label
plywood_var = tk.BooleanVar(value=False)    # VARIABLE = BooleanVar OBJECT - holds the plywood tick; starts unticked
plywood_check = tk.Checkbutton(roof_type_row, text="Plywood (steep)", variable=plywood_var, bg=CHARCOAL, fg=LIGHT_TEXT, selectcolor=CHARCOAL, activebackground=CHARCOAL, activeforeground=LIGHT_TEXT, font=("Arial", 11))    # VARIABLE = Checkbutton WIDGET - the plywood tick box, only used when the roof type is Steep
plywood_check.pack(side="left", padx=6)    # pack() FUNCTION - the tick box sits next to the roof type menu

siding_frame = tk.Frame(form_frame, bg=CHARCOAL)    # VARIABLE = Frame WIDGET - the boxes only a siding job needs
siding_frame.pack(fill="x", pady=2)    # pack() FUNCTION - places the siding boxes in the form; job_type_changed hides them until Siding is picked
floors_var = tk.BooleanVar(value=False)    # VARIABLE = BooleanVar OBJECT - holds the tall house tick; starts unticked
floors_check = tk.Checkbutton(siding_frame, text="House more than 2 floors high", variable=floors_var, bg=CHARCOAL, fg=LIGHT_TEXT, selectcolor=CHARCOAL, activebackground=CHARCOAL, activeforeground=LIGHT_TEXT, font=("Arial", 11))    # VARIABLE = Checkbutton WIDGET - the tall house tick box; a ticked box means the $1500 per square rate, which already includes the difficult things
floors_check.pack(anchor="w")    # pack() FUNCTION - places the tick box in the siding boxes
insulation_var = tk.BooleanVar(value=False)    # VARIABLE = BooleanVar OBJECT - holds the insulation tick; starts unticked
insulation_check = tk.Checkbutton(siding_frame, text="Siding with insulation", variable=insulation_var, bg=CHARCOAL, fg=LIGHT_TEXT, selectcolor=CHARCOAL, activebackground=CHARCOAL, activeforeground=LIGHT_TEXT, font=("Arial", 11))    # VARIABLE = Checkbutton WIDGET - the insulation tick box; only asked when the house is not tall
insulation_check.pack(anchor="w")    # pack() FUNCTION - places the tick box under the tall house one

button_row = tk.Frame(form_frame, bg=CHARCOAL)    # VARIABLE = Frame WIDGET - holds the Calculate and Save buttons
button_row.pack(fill="x", pady=8)    # pack() FUNCTION - places the button row under the form boxes
calculate_button = make_button(button_row, "Calculate Price", price_it)    # VARIABLE = Button WIDGET - works out the price and shows the breakdown
calculate_button.pack(side="left", padx=4)    # pack() FUNCTION - the button sits on the left of the row
save_button = make_button(button_row, "Save Estimate", save_it)    # VARIABLE = Button WIDGET - saves the priced job as a new estimate
save_button.pack(side="left", padx=4)    # pack() FUNCTION - the button sits next to Calculate

result_title = tk.Label(form_frame, text="Price breakdown", bg=CHARCOAL, fg=LIGHT_TEXT, font=("Arial", 12, "bold"))    # VARIABLE = Label WIDGET - the result box title
result_title.pack(anchor="w", pady=2)    # pack() FUNCTION - places the title over the result box
result_box = tk.Text(form_frame, height=8, width=42, bg=ENTRY_BG, fg=LIGHT_TEXT, insertbackground=LIGHT_TEXT, font=("Arial", 11), relief="sunken", borderwidth=3)    # VARIABLE = Text WIDGET - shows the area, squares, and price lines after Calculate; carved in with a sunken edge
result_box.pack(fill="x")    # pack() FUNCTION - the result box stretches across the form

list_frame = tk.Frame(body, bg=CHARCOAL, padx=12, pady=12, relief="raised", borderwidth=3)    # VARIABLE = Frame WIDGET - the Saved Estimates box on the right, with a raised edge
list_frame.pack(side="left", fill="both", expand=True, padx=10)    # pack() FUNCTION - the list box takes the rest of the window width

list_title = tk.Label(list_frame, text="Saved Estimates", bg=CHARCOAL, fg=LIGHT_TEXT, font=("Arial", 14, "bold"))    # VARIABLE = Label WIDGET - the list box title
list_title.pack(anchor="w", pady=4)    # pack() FUNCTION - places the title at the top of the list box

list_box = tk.Listbox(list_frame, bg=ENTRY_BG, fg=LIGHT_TEXT, font=("Arial", 11), height=12, relief="sunken", borderwidth=3, selectbackground="#b87333", selectforeground="white")    # VARIABLE = Listbox WIDGET - the clickable list of saved estimates, carved in with a sunken edge; the picked line turns copper
list_box.pack(fill="x")    # pack() FUNCTION - the list stretches across its box
list_box.bind("<Double-Button-1>", on_double_click)    # bind() FUNCTION - a double-click on a line shows its details

search_row = tk.Frame(list_frame, bg=CHARCOAL)    # VARIABLE = Frame WIDGET - holds the search box and its buttons
search_row.pack(fill="x", pady=6)    # pack() FUNCTION - places the search row under the list
search_entry = tk.Entry(search_row, bg=ENTRY_BG, fg=LIGHT_TEXT, insertbackground=LIGHT_TEXT, font=("Arial", 11), width=20, relief="sunken", borderwidth=3)    # VARIABLE = Entry WIDGET - the search typing box, carved in with a sunken edge; part of a customer name goes here
search_entry.pack(side="left")    # pack() FUNCTION - the box sits on the left of the row
search_button = make_button(search_row, "Search", search_it)    # VARIABLE = Button WIDGET - shows only the estimates whose name matches the search box
search_button.pack(side="left", padx=4)    # pack() FUNCTION - the button sits next to the search box
show_all_button = make_button(search_row, "Show All", show_all_it)    # VARIABLE = Button WIDGET - brings back the full saved list
show_all_button.pack(side="left", padx=4)    # pack() FUNCTION - the button sits next to Search

sort_row = tk.Frame(list_frame, bg=CHARCOAL)    # VARIABLE = Frame WIDGET - holds the sort buttons
sort_row.pack(fill="x", pady=2)    # pack() FUNCTION - places the sort row under the search row
sort_total_button = make_button(sort_row, "Sort by Total", sort_total_it)    # VARIABLE = Button WIDGET - shows the list from the smallest total to the biggest
sort_total_button.pack(side="left", padx=4)    # pack() FUNCTION - the button sits on the left of the row
sort_name_button = make_button(sort_row, "Sort by Name", sort_name_it)    # VARIABLE = Button WIDGET - shows the list A to Z by customer name
sort_name_button.pack(side="left", padx=4)    # pack() FUNCTION - the button sits next to Sort by Total

status_row = tk.Frame(list_frame, bg=CHARCOAL)    # VARIABLE = Frame WIDGET - holds the stage menu and its two buttons
status_row.pack(fill="x", pady=2)    # pack() FUNCTION - places the status row under the sort row
status_var = tk.StringVar(value="Draft")    # VARIABLE = StringVar OBJECT - holds the stage he picked; starts on Draft
status_menu = tk.OptionMenu(status_row, status_var, *STATUSES)    # VARIABLE = OptionMenu WIDGET - the drop-down with the four stages from the logic file, so the words always match
status_menu.configure(font=("Arial", 11), bg=ENTRY_BG, fg=LIGHT_TEXT, activebackground=ENTRY_BG, activeforeground=LIGHT_TEXT)    # configure() FUNCTION - styles the menu like the typing boxes
status_menu.pack(side="left")    # pack() FUNCTION - the menu sits on the left of the row
status_button = make_button(status_row, "Change Status", status_it)    # VARIABLE = Button WIDGET - moves the clicked estimate to the picked stage
status_button.pack(side="left", padx=4)    # pack() FUNCTION - the button sits next to the menu
filter_button = make_button(status_row, "Filter by Status", filter_it)    # VARIABLE = Button WIDGET - shows only the estimates in the picked stage
filter_button.pack(side="left", padx=4)    # pack() FUNCTION - the button sits next to Change Status

action_row = tk.Frame(list_frame, bg=CHARCOAL)    # VARIABLE = Frame WIDGET - holds the view, edit, and delete buttons
action_row.pack(fill="x", pady=6)    # pack() FUNCTION - places the action row under the status row
view_button = make_button(action_row, "View Details", view_it)    # VARIABLE = Button WIDGET - shows the clicked estimate in the details box
view_button.pack(side="left", padx=4)    # pack() FUNCTION - the button sits on the left of the row
edit_button = make_button(action_row, "Edit Customer Info", edit_it)    # VARIABLE = Button WIDGET - saves the form boxes as the clicked estimate's new customer info
edit_button.pack(side="left", padx=4)    # pack() FUNCTION - the button sits next to View Details
delete_button = make_button(action_row, "Delete", delete_it)    # VARIABLE = Button WIDGET - deletes the clicked estimate after a yes/no pop-up
delete_button.pack(side="left", padx=4)    # pack() FUNCTION - the button sits next to Edit

details_title = tk.Label(list_frame, text="Estimate details", bg=CHARCOAL, fg=LIGHT_TEXT, font=("Arial", 12, "bold"))    # VARIABLE = Label WIDGET - the details box title
details_title.pack(anchor="w", pady=2)    # pack() FUNCTION - places the title over the details box
details_box = tk.Text(list_frame, height=13, bg=ENTRY_BG, fg=LIGHT_TEXT, insertbackground=LIGHT_TEXT, font=("Arial", 11), relief="sunken", borderwidth=3)    # VARIABLE = Text WIDGET - shows every saved part of the clicked estimate; carved in with a sunken edge
details_box.pack(fill="both", expand=True)    # pack() FUNCTION - the details box fills the rest of the list frame

job_type_changed()    # FUNCTION CALL - shows the roof boxes and hides the siding boxes, matching the starting pick of Roof
refresh_list()    # FUNCTION CALL - fills the list box with the saved estimates when the window opens

window.mainloop()    # mainloop() FUNCTION - keeps the window open and waiting for clicks until he closes it
