# Roof Estimate - Final Sprint (Sprint 3 pricing added)
# US-01: Create an estimate / US-02: Calculate area, squares, total
# US-03: Save an estimate and view the saved list
# Sprint 2 split: the math lives in estimate_logic.py, the file work lives in estimate_store.py,
# and this file only talks to the user (Single Responsibility).
# Final Sprint: creating an estimate now prices it the real way - the 10 percent waste is
# added to the area, the squares come from that total area, and the total is the squares
# times the charge per square for the job. The charge covers material, plywood, and labor.


from estimate_logic import calculate_area, calculate_squares, calculate_total   # IMPORT - brings in the math functions
from estimate_logic import calculate_area_with_waste, roof_price_per_square, siding_price_per_square, pick_price_per_square   # IMPORT - brings in the Sprint 3 pricing functions
from estimate_logic import is_valid_name, is_valid_address, is_valid_phone, is_valid_measurement, is_valid_status, make_estimate, set_status    # IMPORT - brings in the checking and record functions
from estimate_logic import is_valid_job_type, is_valid_roof_type, match_choice    # IMPORT - brings in the Sprint 3 checking functions
from estimate_logic import STATUSES, JOB_TYPES, ROOF_TYPES    # IMPORT - brings in the word lists, so typed words can be matched to them in any capitals
from estimate_logic import search_by_name, filter_by_status, sort_by_total, sort_by_name, delete_estimate, update_customer_info    # IMPORT - brings in the manage functions (search, filter, sort, delete, edit)
from estimate_store import EstimateStore          # IMPORT - brings in the store class


def print_estimate_list(estimates):               # FUNCTION - prints any list of estimates in the saved list format, so the manage sections below do not each repeat the loop
    number = 1                                    # VARIABLE - counts the estimates as the list prints
    for estimate in estimates:                    # LOOP - goes through each estimate, one at a time
        print(number, "Name:", estimate["name"], "- Squares:", estimate["squares"], "- Total: $", estimate["total"], "- Status:", estimate.get("status", "Draft"))   # print() FUNCTION - shows number, name, squares, total, status from the DICTIONARY; get() shows Draft for old estimates that have no status saved
        number = number + 1                       # VARIABLE = CALCULATION - moves the counter to the next number


def main(store):                                  # FUNCTION - runs the program; the store is handed in, not made here (Dependency Inversion)

    estimates = store.load()                      # VARIABLE = LIST - the saved estimates, read by the store

    print("Roof Estimate")                        # print() FUNCTION - shows text on screen
    print("Create a new estimate")                # print() FUNCTION - shows text on screen

    customer_name = input("Customer name: ")      # VARIABLE = input() FUNCTION - waits for typing, saves it in customer_name

    if is_valid_name(customer_name) == False:     # IF - checks if the name is empty, using the logic function
        print("Error: Customer name cannot be empty.")   # print() FUNCTION - shows the error message
        exit()                                    # exit() FUNCTION - stops the program

    address = input("Customer address: ")         # VARIABLE = input() FUNCTION - waits for typing, saves it in address

    if is_valid_address(address) == False:        # IF - checks if the address is empty, using the logic function
        print("Error: Customer address cannot be empty.")   # print() FUNCTION - shows the error message
        exit()                                    # exit() FUNCTION - stops the program

    phone = input("Customer phone: ")             # VARIABLE = input() FUNCTION - waits for typing, saves it in phone

    if is_valid_phone(phone) == False:            # IF - checks if the phone is empty, using the logic function
        print("Error: Customer phone cannot be empty.")   # print() FUNCTION - shows the error message
        exit()                                    # exit() FUNCTION - stops the program

    try:                                          # TRY - try to read the length as a number
        length = float(input("Roof length in feet: "))   # VARIABLE = float() FUNCTION changes typing to a decimal number, input() asks for it
    except ValueError:                            # EXCEPT - runs only if the typing was not a number
        print("Error: Roof length must be a number only, like 40.")   # print() FUNCTION - shows the error message
        exit()                                    # exit() FUNCTION - stops the program

    if is_valid_measurement(length) == False:     # IF - checks if length is 0 or less, using the logic function
        print("Error: Roof length must be more than 0.")   # print() FUNCTION - shows the error message
        exit()                                    # exit() FUNCTION - stops the program

    try:                                          # TRY - try to read the width as a number
        width = float(input("Roof width in feet: "))   # VARIABLE = float() + input() FUNCTIONS - same as length
    except ValueError:                            # EXCEPT - runs only if the typing was not a number
        print("Error: Roof width must be a number only, like 50.")   # print() FUNCTION - shows the error message
        exit()                                    # exit() FUNCTION - stops the program

    if is_valid_measurement(width) == False:      # IF - checks if width is 0 or less, using the logic function
        print("Error: Roof width must be more than 0.")   # print() FUNCTION - shows the error message
        exit()                                    # exit() FUNCTION - stops the program

    area = calculate_area(length, width)          # VARIABLE = CALCULATION - the logic function times length by width
    area_with_waste = calculate_area_with_waste(area)   # VARIABLE = CALCULATION - the logic function adds the 10 percent waste to the area, because the crew wastes material sometimes
    squares = calculate_squares(area_with_waste)   # VARIABLE = CALCULATION - the logic function divides the total area with waste by 100

    typed_job_type = input("Job type: Type Roof or Siding: ")   # VARIABLE = input() FUNCTION - waits for typing, saves what he typed

    job_type = match_choice(typed_job_type, JOB_TYPES)   # VARIABLE = FUNCTION CALL - matches the typed word to the list in any capitals, so roof and ROOF both work

    if is_valid_job_type(job_type) == False:      # IF - checks if the matched job type word is real, using the logic function; no match comes back empty and fails here
        print("Error: Job type must be Roof or Siding.")   # print() FUNCTION - shows the error message
        exit()                                    # exit() FUNCTION - stops the program

    if job_type == "Roof":                        # IF - a roofing job is charged per square by its roof type

        print("Roof types: Walk-on, Slider, Steep")   # print() FUNCTION - shows the 3 roof types to pick from

        typed_roof_type = input("Roof type: ")    # VARIABLE = input() FUNCTION - waits for typing, saves what he typed

        roof_type = match_choice(typed_roof_type, ROOF_TYPES)   # VARIABLE = FUNCTION CALL - matches the typed word to the list in any capitals, so steep and STEEP both work

        if is_valid_roof_type(roof_type) == False:   # IF - checks if the matched roof type word is real, using the logic function; no match comes back empty and fails here
            print("Error: Roof type must be Walk-on, Slider, or Steep.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

        plywood = False                           # VARIABLE - most roofs do not get the plywood question; it starts as no plywood

        if roof_type == "Steep":                  # IF - only a steep roof asks about plywood
            plywood_answer = input("Does the steep roof have plywood? Type y or n: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in plywood_answer
            if plywood_answer == "y":             # IF - the answer is yes
                plywood = True                    # VARIABLE - remembers that this steep roof has plywood

        price_per_square = roof_price_per_square(roof_type, plywood)   # VARIABLE = CALCULATION - the logic function looks up the charge for one square; the charge covers material, plywood, and labor

    else:                                         # ELSE - a siding job is charged per square by height and insulation

        floors_answer = input("Is the house more than 2 floors high? Type y or n: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in floors_answer

        more_than_two_floors = False              # VARIABLE - the house starts as not tall
        if floors_answer == "y":                  # IF - the answer is yes
            more_than_two_floors = True           # VARIABLE - remembers that this house is more than 2 floors high

        insulation = False                        # VARIABLE - the siding starts as no insulation; a tall house does not need the question because its rate already covers it

        if more_than_two_floors == False:         # IF - only a house 2 floors or less asks about insulation
            insulation_answer = input("Will the siding have insulation? Type y or n: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in insulation_answer
            if insulation_answer == "y":          # IF - the answer is yes
                insulation = True                 # VARIABLE - remembers that this siding has insulation

        price_per_square = siding_price_per_square(more_than_two_floors, insulation)   # VARIABLE = CALCULATION - the logic function looks up the siding charge for one square; the charge covers the material and the labor

    typed_price = input("Your standard price is $" + str(price_per_square) + " per square. Type your own price per square, or press Enter to use the standard price: ")   # VARIABLE = input() FUNCTION - waits for typing; Enter alone keeps the standard price
    price_per_square = pick_price_per_square(price_per_square, typed_price)   # VARIABLE = CALCULATION - the logic function picks his typed price, or keeps the standard price

    if price_per_square == 0:                     # IF - the typed price was not a usable number
        print("Error: The price per square must be a number bigger than 0.")   # print() FUNCTION - shows the error message
        return                                    # RETURN - stops the program here; nothing is saved

    total = calculate_total(squares, price_per_square)   # VARIABLE = CALCULATION - the logic function times the squares by the charge per square

    print()                                       # print() FUNCTION - blank line for spacing
    print("Estimate for:", customer_name)         # print() FUNCTION - shows text + the VARIABLE customer_name
    print("Roof area:", area, "sq ft")            # print() FUNCTION - shows the area VARIABLE
    print("Total area with waste:", area_with_waste, "sq ft")   # print() FUNCTION - shows the total area VARIABLE, with the 10 percent waste added
    print("Squares:", squares)                    # print() FUNCTION - shows the squares VARIABLE
    print("Price per square: $", price_per_square)   # print() FUNCTION - shows the charge per square VARIABLE
    print("Total price: $", total)                # print() FUNCTION - shows the total VARIABLE

    new_estimate = make_estimate(customer_name, address, phone, length, width, area, area_with_waste, squares, job_type, price_per_square, total)   # VARIABLE = DICTIONARY - the logic function builds one estimate record with everything in it
    estimates.append(new_estimate)                # append() FUNCTION - adds the new estimate to the list

    store.save(estimates)                         # FUNCTION CALL - the store writes the list into the file

    print()                                       # print() FUNCTION - blank line for spacing
    print("Saved estimates:")                     # print() FUNCTION - shows the list title

    number = 1                                    # VARIABLE - counts the estimates as the list prints

    for estimate in estimates:                    # LOOP - goes through each saved estimate, one at a time
        print(number, "Name:", estimate["name"], "- Squares:", estimate["squares"], "- Total: $", estimate["total"], "- Status:", estimate.get("status", "Draft"))   # print() FUNCTION - shows number, name, squares, total, status from the DICTIONARY; get() shows Draft for old estimates that have no status saved
        number = number + 1                       # VARIABLE = CALCULATION - moves the counter to the next number

    print()                                       # print() FUNCTION - blank line for spacing

    change = input("Do you want to change the status of an estimate? Type y or n: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in change

    if change == "y":                             # IF - only runs when the answer is y

        try:                                      # TRY - try to read the estimate number as a whole number
            pick = int(input("Type the number of the estimate: "))   # VARIABLE = int() FUNCTION changes typing to a whole number, input() asks for it
        except ValueError:                        # EXCEPT - runs only if the typing was not a number
            print("Error: Please type a number only.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

        if pick < 1 or pick > len(estimates):     # IF - the number is not on the list
            print("Error: That number is not on the list.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

        print("Stages: Draft, Submitted, Approved, Completed")   # print() FUNCTION - shows the 4 stages to pick from

        typed_status = input("Type the new status: ")   # VARIABLE = input() FUNCTION - waits for typing, saves what he typed

        new_status = match_choice(typed_status, STATUSES)   # VARIABLE = FUNCTION CALL - matches the typed word to the stages list in any capitals, so submitted and SUBMITTED both work

        if set_status(estimates[pick - 1], new_status) == False:   # IF - the logic function says the word is not a real stage; pick - 1 because the list starts counting at 0
            print("Error: Status must be Draft, Submitted, Approved, or Completed.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

        store.save(estimates)                     # FUNCTION CALL - the store writes the list with the new status into the file

        print()                                   # print() FUNCTION - blank line for spacing
        print("Status changed. Saved estimates:")   # print() FUNCTION - shows the list title again

        number = 1                                # VARIABLE - starts the counting again at 1

        for estimate in estimates:                # LOOP - goes through each saved estimate, one at a time
            print(number, "Name:", estimate["name"], "- Squares:", estimate["squares"], "- Total: $", estimate["total"], "- Status:", estimate.get("status", "Draft"))   # print() FUNCTION - shows the list with the new status in it
            number = number + 1                   # VARIABLE = CALCULATION - moves the counter to the next number

    print()                                       # print() FUNCTION - blank line for spacing

    view = input("Do you want to see the details of an estimate? Type y or n: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in view

    if view == "y":                               # IF - only runs when the answer is y

        try:                                      # TRY - try to read the estimate number as a whole number
            pick = int(input("Type the number of the estimate: "))   # VARIABLE = int() FUNCTION changes typing to a whole number, input() asks for it
        except ValueError:                        # EXCEPT - runs only if the typing was not a number
            print("Error: Please type a number only.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

        if pick < 1 or pick > len(estimates):     # IF - the number is not on the list
            print("Error: That number is not on the list.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

        estimate = estimates[pick - 1]            # VARIABLE = DICTIONARY - the one estimate he picked; pick - 1 because the list starts counting at 0

        print()                                   # print() FUNCTION - blank line for spacing
        print("Estimate details:")                # print() FUNCTION - shows the title
        print("Name:", estimate.get("name", "Not saved"))   # print() FUNCTION - shows the name; get() prints Not saved for old estimates missing a part
        print("Address:", estimate.get("address", "Not saved"))   # print() FUNCTION - shows the address
        print("Phone:", estimate.get("phone", "Not saved"))   # print() FUNCTION - shows the phone number
        print("Roof length:", estimate.get("length", "Not saved"), "feet")   # print() FUNCTION - shows the length
        print("Roof width:", estimate.get("width", "Not saved"), "feet")   # print() FUNCTION - shows the width
        print("Roof area:", estimate.get("area", "Not saved"), "sq ft")   # print() FUNCTION - shows the area
        print("Total area with waste:", estimate.get("area_with_waste", "Not saved"), "sq ft")   # print() FUNCTION - shows the total area with the 10 percent waste added; old estimates have none saved
        print("Squares:", estimate.get("squares", "Not saved"))   # print() FUNCTION - shows the squares
        print("Job type:", estimate.get("job_type", "Not saved"))   # print() FUNCTION - shows the job type; old estimates from before Sprint 3 have none saved
        print("Price per square: $", estimate.get("price_per_square", "Not saved"))   # print() FUNCTION - shows the charge per square; old estimates have none saved
        print("Total price: $", estimate.get("total", "Not saved"))   # print() FUNCTION - shows the total price
        print("Status:", estimate.get("status", "Draft"))   # print() FUNCTION - shows the status

    print()                                       # print() FUNCTION - blank line for spacing

    search = input("Do you want to search the estimates by customer name? Type y or n: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in search

    if search == "y":                             # IF - only runs when the answer is y

        search_word = input("Type part of the customer name: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in search_word

        results = search_by_name(estimates, search_word)   # VARIABLE = LIST - the logic function finds the matching estimates

        if len(results) == 0:                     # IF - no estimate matched the search word; len() counts the results
            print("No estimates match that name.")   # print() FUNCTION - tells him nothing matched
        else:                                     # ELSE - at least one estimate matched
            print()                               # print() FUNCTION - blank line for spacing
            print("Matching estimates:")          # print() FUNCTION - shows the title
            print_estimate_list(results)          # FUNCTION CALL - prints the matches in the saved list format

    print()                                       # print() FUNCTION - blank line for spacing

    view_list = input("Do you want to see the list sorted or filtered? Type y or n: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in view_list

    if view_list == "y":                          # IF - only runs when the answer is y

        choice = input("Type total to sort by total price, name to sort A to Z, or status to filter by stage: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in choice

        if choice == "total":                     # IF - he wants the list sorted by total price
            print()                               # print() FUNCTION - blank line for spacing
            print("Estimates by total price, smallest first:")   # print() FUNCTION - shows the title
            print_estimate_list(sort_by_total(estimates))   # FUNCTION CALL - the logic function sorts, then the list prints

        elif choice == "name":                    # ELIF - he wants the list sorted by customer name instead
            print()                               # print() FUNCTION - blank line for spacing
            print("Estimates A to Z by name:")    # print() FUNCTION - shows the title
            print_estimate_list(sort_by_name(estimates))   # FUNCTION CALL - the logic function sorts, then the list prints

        elif choice == "status":                  # ELIF - he wants to see only one stage instead
            print("Stages: Draft, Submitted, Approved, Completed")   # print() FUNCTION - shows the 4 stages to pick from
            typed_status = input("Type the status: ")   # VARIABLE = input() FUNCTION - waits for typing, saves what he typed
            status_word = match_choice(typed_status, STATUSES)   # VARIABLE = FUNCTION CALL - matches the typed word to the stages list in any capitals
            if is_valid_status(status_word) == False:   # IF - the word is not a real stage
                print("Error: Status must be Draft, Submitted, Approved, or Completed.")   # print() FUNCTION - shows the error message
                exit()                            # exit() FUNCTION - stops the program
            results = filter_by_status(estimates, status_word)   # VARIABLE = LIST - the logic function finds the estimates in that stage
            if len(results) == 0:                 # IF - no estimate is in that stage; len() counts the results
                print("No estimates are in that stage.")   # print() FUNCTION - tells him nothing matched
            else:                                 # ELSE - at least one estimate is in that stage
                print()                           # print() FUNCTION - blank line for spacing
                print("Estimates in stage:", status_word)   # print() FUNCTION - shows the title with the stage
                print_estimate_list(results)      # FUNCTION CALL - prints the matches in the saved list format

        else:                                     # ELSE - he typed a word the program does not know
            print("Error: Please type total, name, or status.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

    print()                                       # print() FUNCTION - blank line for spacing

    edit = input("Do you want to edit the customer info of an estimate? Type y or n: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in edit

    if edit == "y":                               # IF - only runs when the answer is y

        try:                                      # TRY - try to read the estimate number as a whole number
            pick = int(input("Type the number of the estimate: "))   # VARIABLE = int() FUNCTION changes typing to a whole number, input() asks for it
        except ValueError:                        # EXCEPT - runs only if the typing was not a number
            print("Error: Please type a number only.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

        if pick < 1 or pick > len(estimates):     # IF - the number is not on the list
            print("Error: That number is not on the list.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

        new_name = input("New customer name: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in new_name
        new_address = input("New customer address: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in new_address
        new_phone = input("New customer phone: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in new_phone

        if update_customer_info(estimates[pick - 1], new_name, new_address, new_phone) == False:   # IF - the logic function refused the change because a field was empty; pick - 1 because the list starts counting at 0
            print("Error: Name, address, and phone cannot be empty.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

        store.save(estimates)                     # FUNCTION CALL - the store writes the list with the new info into the file

        print()                                   # print() FUNCTION - blank line for spacing
        print("Customer info changed. Saved estimates:")   # print() FUNCTION - shows the title
        print_estimate_list(estimates)            # FUNCTION CALL - prints the list with the change in it

    print()                                       # print() FUNCTION - blank line for spacing

    delete = input("Do you want to delete an estimate? Type y or n: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in delete

    if delete == "y":                             # IF - only runs when the answer is y

        try:                                      # TRY - try to read the estimate number as a whole number
            pick = int(input("Type the number of the estimate: "))   # VARIABLE = int() FUNCTION changes typing to a whole number, input() asks for it
        except ValueError:                        # EXCEPT - runs only if the typing was not a number
            print("Error: Please type a number only.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

        if pick < 1 or pick > len(estimates):     # IF - the number is not on the list
            print("Error: That number is not on the list.")   # print() FUNCTION - shows the error message
            exit()                                # exit() FUNCTION - stops the program

        sure = input("Are you sure? Type y or n: ")   # VARIABLE = input() FUNCTION - waits for typing, saves it in sure

        if sure == "y":                           # IF - he confirmed the delete
            delete_estimate(estimates, pick)      # FUNCTION CALL - the logic function removes the estimate from the list
            store.save(estimates)                 # FUNCTION CALL - the store writes the list without it into the file
            print()                               # print() FUNCTION - blank line for spacing
            print("Estimate deleted. Saved estimates:")   # print() FUNCTION - shows the title
            print_estimate_list(estimates)        # FUNCTION CALL - prints the list with the estimate gone
        else:                                     # ELSE - he did not confirm
            print("Delete cancelled. Nothing was deleted.")   # print() FUNCTION - tells him the delete did not happen


store = EstimateStore("estimates.json")           # VARIABLE = OBJECT - the real store, made here and handed to main
main(store)                                       # FUNCTION CALL - runs the program with the real store handed in
