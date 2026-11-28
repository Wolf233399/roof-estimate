# Estimate Logic - Final Sprint (Sprint 3 pricing added)
# This file holds the math and the checking rules for an estimate.
# It does not talk to the user and it does not touch any file.


STATUSES = ["Draft", "Submitted", "Approved", "Completed"]    # VARIABLE = LIST - the only stages an estimate can be in; one list, one place to change

JOB_TYPES = ["Roof", "Siding"]    # VARIABLE = LIST - the only job types the program prices; one list, one place to change

ROOF_TYPES = ["Walk-on", "Slider", "Steep"]    # VARIABLE = LIST - the only roof types the program prices; one list, one place to change


def calculate_area(length, width):    # FUNCTION - works out the roof area
    area = length * width    # VARIABLE = CALCULATION - length times width
    return area    # RETURN - hands the area back to the caller


def calculate_squares(area):    # FUNCTION - works out how many squares the roof is
    squares = area / 100    # VARIABLE = CALCULATION - 100 sq ft = 1 square
    return squares    # RETURN - hands the squares back to the caller


def calculate_area_with_waste(area):    # FUNCTION - works out the total area with the 10 percent waste added
    area_with_waste = area * 1.10    # VARIABLE = CALCULATION - the area plus 10 percent extra, because the crew wastes material sometimes
    area_with_waste = round(area_with_waste, 2)    # VARIABLE = round() FUNCTION - rounds to 2 decimal places so 2200.0000001 becomes 2200.0
    return area_with_waste    # RETURN - hands the total area with waste back to the caller


def roof_price_per_square(roof_type, plywood):    # FUNCTION - works out the charge for one square of a roofing job; the charge covers everything: material, plywood, and labor
    if roof_type == "Walk-on":    # IF - a walk-on roof is the easiest kind
        return 800    # RETURN - walk-on costs 800 dollars per square
    if roof_type == "Slider":    # IF - a slider roof is harder than a walk-on
        return 1000    # RETURN - slider costs 1000 dollars per square
    if roof_type == "Steep":    # IF - a steep roof is the hardest kind
        if plywood == True:    # IF - steep with plywood costs the most, because the plywood is inside the charge
            return 1500    # RETURN - steep with plywood costs 1500 dollars per square
        return 1000    # RETURN - steep without plywood costs 1000 dollars per square
    return 0    # RETURN - an unknown roof type has no charge; the checker below keeps unknown words out


def siding_price_per_square(more_than_two_floors, insulation):    # FUNCTION - works out the siding price for one square
    if more_than_two_floors == True:    # IF - a house more than 2 floors high uses the tall house rate, and that rate is the whole price per square
        return 1500    # RETURN - tall house siding costs 1500 dollars per square
    if insulation == True:    # IF - siding with insulation costs more, because the old insulation is torn off to install the new one
        return 1000    # RETURN - siding with insulation costs 1000 dollars per square
    return 800    # RETURN - siding without insulation costs 800 dollars per square


def calculate_total(squares, price_per_square):    # FUNCTION - works out the total price of a job
    total = squares * price_per_square    # VARIABLE = CALCULATION - the squares (worked out from the area with waste) times the charge per square; the charge already covers material, plywood, and labor, and there is no separate profit line because profit is already in the prices
    total = round(total, 2)    # VARIABLE = round() FUNCTION - rounds the money to 2 decimal places
    return total    # RETURN - hands the total price back to the caller


def pick_price_per_square(standard_price, typed_text):    # FUNCTION - picks the charge for one square: his own typed price wins, and an empty answer keeps the standard price from his list
    typed_text = typed_text.strip()    # VARIABLE = strip() FUNCTION - takes spaces off both ends of what was typed
    if typed_text == "":    # IF - nothing was typed, so the standard price is used
        return standard_price    # RETURN - hands back the standard price from his list
    try:    # TRY - the typing might not be a number
        own_price = float(typed_text)    # VARIABLE = float() FUNCTION - changes the typing into a decimal number
    except ValueError:    # EXCEPT - runs only if the typing was not a number
        return 0    # RETURN - 0 means the typed price is not usable, and the caller shows an error
    if own_price <= 0:    # IF - a price of 0 or less is not a real price
        return 0    # RETURN - 0 means the typed price is not usable
    return round(own_price, 2)    # RETURN - hands back his own price, rounded to 2 decimal places


def is_valid_name(customer_name):    # FUNCTION - checks the customer name
    if customer_name == "":    # IF - an empty name is not allowed
        return False    # RETURN - False means not valid
    return True    # RETURN - True means valid


def is_valid_address(address):    # FUNCTION - checks the customer address
    if address == "":    # IF - an empty address is not allowed
        return False    # RETURN - False means not valid
    return True    # RETURN - True means valid


def is_valid_phone(phone):    # FUNCTION - checks the customer phone number
    if phone == "":    # IF - an empty phone number is not allowed
        return False    # RETURN - False means not valid
    return True    # RETURN - True means valid


def is_valid_measurement(number):    # FUNCTION - checks a roof measurement
    if number <= 0:    # IF - zero or negative is not allowed
        return False    # RETURN - False means not valid
    return True    # RETURN - True means valid


def is_valid_status(status):    # FUNCTION - checks a status word
    if status in STATUSES:    # IF - the word is one of the stages in the STATUSES list
        return True    # RETURN - True means valid
    return False    # RETURN - False means not valid


def is_valid_job_type(job_type):    # FUNCTION - checks a job type word
    if job_type in JOB_TYPES:    # IF - the word is one of the job types in the JOB_TYPES list
        return True    # RETURN - True means valid
    return False    # RETURN - False means not valid


def is_valid_roof_type(roof_type):    # FUNCTION - checks a roof type word
    if roof_type in ROOF_TYPES:    # IF - the word is one of the roof types in the ROOF_TYPES list
        return True    # RETURN - True means valid
    return False    # RETURN - False means not valid


def match_choice(typed_word, choices):    # FUNCTION - finds the choice that matches what was typed, ignoring capital letters, so steep and STEEP both find Steep
    for choice in choices:    # LOOP - goes through each choice word, one at a time
        if typed_word.lower() == choice.lower():    # IF - the typed word matches this choice when both are small letters; lower() makes capital letters not matter
            return choice    # RETURN - hands back the choice spelled the way the list spells it
    return ""    # RETURN - an empty word means nothing matched


def set_status(estimate, new_status):    # FUNCTION - changes the status saved in one estimate
    if is_valid_status(new_status) == False:    # IF - the new status word is not a real stage
        return False    # RETURN - False means nothing was changed
    estimate["status"] = new_status    # VARIABLE - writes the new status into the estimate record
    return True    # RETURN - True means the status was changed


def make_estimate(customer_name, address, phone, length, width, area, area_with_waste, squares, job_type, price_per_square, total):    # FUNCTION - builds one estimate record
    new_estimate = {"name": customer_name, "address": address, "phone": phone, "length": length, "width": width, "area": area, "area_with_waste": area_with_waste, "squares": squares, "job_type": job_type, "price_per_square": price_per_square, "total": total, "status": "Draft"}    # VARIABLE = DICTIONARY - one estimate with everything saved, and every new one starts as Draft
    return new_estimate    # RETURN - hands the new estimate back to the caller


def search_by_name(estimates, search_word):    # FUNCTION - finds the estimates whose customer name contains the search word
    results = []    # VARIABLE = LIST - starts empty; the matches are added one at a time
    for estimate in estimates:    # LOOP - goes through each saved estimate, one at a time
        if search_word.lower() in estimate["name"].lower():    # IF - the search word is inside the name; lower() makes both sides small letters so capital letters do not matter
            results.append(estimate)    # append() FUNCTION - adds the matching estimate to the results
    return results    # RETURN - hands the list of matches back to the caller


def filter_by_status(estimates, status):    # FUNCTION - finds the estimates that are in one stage
    results = []    # VARIABLE = LIST - starts empty; the matches are added one at a time
    for estimate in estimates:    # LOOP - goes through each saved estimate, one at a time
        if estimate.get("status", "Draft") == status:    # IF - the estimate is in the stage he asked for; get() reads Draft for old estimates that have no status saved
            results.append(estimate)    # append() FUNCTION - adds the matching estimate to the results
    return results    # RETURN - hands the list of matches back to the caller


def get_total(estimate):    # FUNCTION - hands back the total of one estimate; the sort functions below use it
    return estimate["total"]    # RETURN - the total price saved in the estimate


def get_name(estimate):    # FUNCTION - hands back the name of one estimate; the sort functions below use it
    return estimate["name"]    # RETURN - the customer name saved in the estimate


def sort_by_total(estimates):    # FUNCTION - puts the estimates in order from the smallest total to the biggest total
    return sorted(estimates, key=get_total)    # RETURN = sorted() FUNCTION - builds a new sorted list, using get_total to read each total; the saved list itself is not changed


def sort_by_name(estimates):    # FUNCTION - puts the estimates in A to Z order by customer name
    return sorted(estimates, key=get_name)    # RETURN = sorted() FUNCTION - builds a new sorted list, using get_name to read each name; the saved list itself is not changed


def delete_estimate(estimates, number):    # FUNCTION - removes one estimate from the list by its list number
    if number < 1 or number > len(estimates):    # IF - the number is not on the list; len() counts how many estimates are saved
        return False    # RETURN - False means nothing was deleted
    estimates.pop(number - 1)    # pop() FUNCTION - removes the estimate at that spot; number - 1 because the list starts counting at 0
    return True    # RETURN - True means the estimate was deleted


def update_customer_info(estimate, new_name, new_address, new_phone):    # FUNCTION - changes the customer info saved in one estimate
    if is_valid_name(new_name) == False:    # IF - the new name is empty
        return False    # RETURN - False means nothing was changed
    if is_valid_address(new_address) == False:    # IF - the new address is empty
        return False    # RETURN - False means nothing was changed
    if is_valid_phone(new_phone) == False:    # IF - the new phone number is empty
        return False    # RETURN - False means nothing was changed
    estimate["name"] = new_name    # VARIABLE - writes the new name into the estimate record
    estimate["address"] = new_address    # VARIABLE - writes the new address into the estimate record
    estimate["phone"] = new_phone    # VARIABLE - writes the new phone number into the estimate record
    return True    # RETURN - True means the customer info was changed
