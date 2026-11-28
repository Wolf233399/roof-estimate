# Tests for estimate_logic.py - Final Sprint (Sprint 3 pricing tests added)
# Each test calls one small function and checks the answer.
# Run them with: py -m pytest


from estimate_logic import calculate_area, calculate_squares, calculate_total   # IMPORT - brings in the math functions to test
from estimate_logic import calculate_area_with_waste, roof_price_per_square, siding_price_per_square, pick_price_per_square   # IMPORT - brings in the Sprint 3 pricing functions to test
from estimate_logic import is_valid_name, is_valid_address, is_valid_phone, is_valid_measurement, is_valid_status, make_estimate, set_status    # IMPORT - brings in the checking and record functions to test
from estimate_logic import is_valid_job_type, is_valid_roof_type, match_choice   # IMPORT - brings in the Sprint 3 checking functions to test
from estimate_logic import search_by_name, filter_by_status, sort_by_total, sort_by_name, delete_estimate, update_customer_info   # IMPORT - brings in the manage functions to test


def test_calculate_area():                        # FUNCTION - tests the area math
    assert calculate_area(40, 50) == 2000        # assert - checks that 40 times 50 is 2000


def test_calculate_squares():                     # FUNCTION - tests the squares math
    assert calculate_squares(2000) == 20         # assert - checks that 2000 divided by 100 is 20


def test_calculate_area_with_waste():             # FUNCTION - tests the area math with the 10 percent waste added
    assert calculate_area_with_waste(2000) == 2200   # assert - checks that 2000 plus 10 percent waste is 2200


def test_calculate_area_with_waste_small_roof():   # FUNCTION - tests the waste math on a smaller roof
    assert calculate_area_with_waste(1000) == 1100   # assert - checks that 1000 plus 10 percent waste is 1100


def test_roof_price_walk_on():                    # FUNCTION - tests the walk-on charge per square
    assert roof_price_per_square("Walk-on", False) == 800   # assert - checks that a walk-on roof charges 800 per square


def test_roof_price_slider():                     # FUNCTION - tests the slider charge per square
    assert roof_price_per_square("Slider", False) == 1000   # assert - checks that a slider roof charges 1000 per square


def test_roof_price_steep_no_plywood():           # FUNCTION - tests the steep charge per square without plywood
    assert roof_price_per_square("Steep", False) == 1000   # assert - checks that a steep roof without plywood charges 1000 per square


def test_roof_price_steep_with_plywood():         # FUNCTION - tests the steep charge per square with plywood
    assert roof_price_per_square("Steep", True) == 1500   # assert - checks that a steep roof with plywood charges 1500 per square


def test_roof_price_unknown_type():               # FUNCTION - tests that an unknown roof type has no charge
    assert roof_price_per_square("Banana", False) == 0   # assert - checks that a made-up roof type charges 0; the checker keeps unknown words out


def test_siding_tall_house_rate():                # FUNCTION - tests the tall house siding rate
    assert siding_price_per_square(True, True) == 1500   # assert - checks that a house more than 2 floors high pays 1500 per square, and the insulation answer does not change it


def test_siding_with_insulation():                # FUNCTION - tests the siding rate with insulation
    assert siding_price_per_square(False, True) == 1000   # assert - checks that siding with insulation costs 1000 per square


def test_siding_without_insulation():             # FUNCTION - tests the siding rate without insulation
    assert siding_price_per_square(False, False) == 800   # assert - checks that siding without insulation costs 800 per square


def test_calculate_total():                       # FUNCTION - tests the total math
    assert calculate_total(22, 1500) == 33000     # assert - checks that 22 squares (20 squares plus the 10 percent waste) times 1500 per square is 33000, the steep roof with plywood example


def test_calculate_total_walk_on():               # FUNCTION - tests the total math on a walk-on job
    assert calculate_total(22, 800) == 17600      # assert - checks that 22 squares times 800 per square is 17600


def test_pick_price_empty_keeps_standard():       # FUNCTION - tests that an empty answer keeps the standard price
    assert pick_price_per_square(1500, "") == 1500   # assert - checks that typing nothing keeps 1500 per square


def test_pick_price_own_price_wins():             # FUNCTION - tests that his own typed price is used
    assert pick_price_per_square(1500, "1200") == 1200   # assert - checks that typing 1200 gives 1200 per square


def test_pick_price_words_are_not_usable():       # FUNCTION - tests that words instead of a number come back 0, meaning not usable
    assert pick_price_per_square(1500, "abc") == 0   # assert - checks that typing letters gives 0


def test_pick_price_zero_is_not_usable():         # FUNCTION - tests that a price of 0 comes back 0, meaning not usable
    assert pick_price_per_square(1500, "0") == 0   # assert - checks that typing 0 gives 0


def test_pick_price_negative_is_not_usable():     # FUNCTION - tests that a negative price comes back 0, meaning not usable
    assert pick_price_per_square(1500, "-5") == 0   # assert - checks that typing a negative number gives 0


def test_good_job_type_is_valid():                # FUNCTION - tests the good job type rule
    assert is_valid_job_type("Roof") == True      # assert - checks that Roof is a real job type
    assert is_valid_job_type("Siding") == True    # assert - checks that Siding is a real job type


def test_bad_job_type_is_not_valid():             # FUNCTION - tests the bad job type rule
    assert is_valid_job_type("Banana") == False   # assert - checks that a made-up word is not a job type


def test_good_roof_type_is_valid():               # FUNCTION - tests the good roof type rule
    assert is_valid_roof_type("Steep") == True    # assert - checks that Steep is a real roof type


def test_bad_roof_type_is_not_valid():            # FUNCTION - tests the bad roof type rule
    assert is_valid_roof_type("Flat") == False    # assert - checks that a word the program does not price is not a roof type here


def test_match_choice_ignores_capitals():         # FUNCTION - tests that a typed word matches a choice in any capitals
    assert match_choice("steep", ["Walk-on", "Slider", "Steep"]) == "Steep"   # assert - checks that small letters find Steep spelled the list way
    assert match_choice("ROOF", ["Roof", "Siding"]) == "Roof"   # assert - checks that all capitals find Roof spelled the list way
    assert match_choice("walk-on", ["Walk-on", "Slider", "Steep"]) == "Walk-on"   # assert - checks that walk-on finds Walk-on with its capital W


def test_match_choice_no_match():                 # FUNCTION - tests that a word that matches nothing comes back empty
    assert match_choice("Banana", ["Roof", "Siding"]) == ""   # assert - checks that a made-up word matches no choice


def test_empty_name_is_not_valid():               # FUNCTION - tests the empty-name rule
    assert is_valid_name("") == False             # assert - checks that an empty name is not valid


def test_typed_name_is_valid():                   # FUNCTION - tests the typed-name rule
    assert is_valid_name("Test") == True          # assert - checks that a typed name is valid


def test_empty_address_is_not_valid():            # FUNCTION - tests the empty-address rule
    assert is_valid_address("") == False          # assert - checks that an empty address is not valid


def test_typed_address_is_valid():                # FUNCTION - tests the typed-address rule
    assert is_valid_address("123 Main St") == True   # assert - checks that a typed address is valid


def test_empty_phone_is_not_valid():              # FUNCTION - tests the empty-phone rule
    assert is_valid_phone("") == False            # assert - checks that an empty phone is not valid


def test_typed_phone_is_valid():                  # FUNCTION - tests the typed-phone rule
    assert is_valid_phone("555-1234") == True     # assert - checks that a typed phone is valid


def test_zero_measurement_is_not_valid():         # FUNCTION - tests the zero-measurement rule
    assert is_valid_measurement(0) == False       # assert - checks that 0 is not valid


def test_negative_measurement_is_not_valid():     # FUNCTION - tests the negative-measurement rule
    assert is_valid_measurement(-5) == False      # assert - checks that -5 is not valid


def test_positive_measurement_is_valid():         # FUNCTION - tests the good-measurement rule
    assert is_valid_measurement(40) == True       # assert - checks that 40 is valid


def test_good_status_is_valid():                  # FUNCTION - tests the good-status rule
    assert is_valid_status("Approved") == True    # assert - checks that Approved is a real stage


def test_bad_status_is_not_valid():               # FUNCTION - tests the bad-status rule
    assert is_valid_status("Banana") == False     # assert - checks that a made-up word is not a stage


def test_empty_status_is_not_valid():             # FUNCTION - tests the empty-status rule
    assert is_valid_status("") == False           # assert - checks that an empty status is not valid


def test_set_status_changes_it():                 # FUNCTION - tests changing a status
    estimate = make_estimate("Test", "123 Main St", "555-1234", 40, 50, 2000, 2200, 22, "Roof", 1500, 33000)   # VARIABLE = DICTIONARY - builds one estimate to change
    assert set_status(estimate, "Submitted") == True   # assert - checks the change was accepted
    assert estimate["status"] == "Submitted"      # assert - checks the record now holds the new status


def test_set_status_rejects_bad_word():           # FUNCTION - tests refusing a bad status word
    estimate = make_estimate("Test", "123 Main St", "555-1234", 40, 50, 2000, 2200, 22, "Roof", 1500, 33000)   # VARIABLE = DICTIONARY - builds one estimate to try to change
    assert set_status(estimate, "Banana") == False   # assert - checks the change was refused
    assert estimate["status"] == "Draft"          # assert - checks the status stayed Draft


def test_make_estimate():                         # FUNCTION - tests the record builder
    result = make_estimate("Test", "123 Main St", "555-1234", 40, 50, 2000, 2200, 22, "Roof", 1500, 33000)   # VARIABLE = DICTIONARY - builds one estimate to check
    assert result["name"] == "Test"               # assert - checks the name part of the record
    assert result["address"] == "123 Main St"     # assert - checks the address part of the record
    assert result["phone"] == "555-1234"          # assert - checks the phone part of the record
    assert result["length"] == 40                 # assert - checks the length part of the record
    assert result["width"] == 50                  # assert - checks the width part of the record
    assert result["area"] == 2000                 # assert - checks the area part of the record
    assert result["area_with_waste"] == 2200      # assert - checks the total area with waste part of the record
    assert result["squares"] == 22                # assert - checks the squares part of the record
    assert result["job_type"] == "Roof"           # assert - checks the job type part of the record
    assert result["price_per_square"] == 1500     # assert - checks the charge per square part of the record
    assert result["total"] == 33000               # assert - checks the total part of the record
    assert result["status"] == "Draft"            # assert - checks a new record starts as Draft


def sample_estimates():                           # FUNCTION - builds a small list of estimates for the manage tests
    first = make_estimate("Maria Lopez", "123 Main St", "555-1234", 40, 50, 2000, 2200, 22, "Roof", 1500, 33000)   # VARIABLE = DICTIONARY - one estimate
    second = make_estimate("John Smith", "456 Oak St", "555-9999", 30, 40, 1200, 1320, 13.2, "Siding", 1000, 13200)   # VARIABLE = DICTIONARY - one estimate
    third = make_estimate("Maria Chen", "789 Pine St", "555-5555", 20, 30, 600, 660, 6.6, "Roof", 800, 5280)   # VARIABLE = DICTIONARY - one estimate
    set_status(second, "Submitted")               # FUNCTION CALL - moves the second estimate to Submitted for the filter test
    return [first, second, third]                 # RETURN - hands the list back to the test


def test_search_by_name_finds_matches():          # FUNCTION - tests searching by part of a name
    results = search_by_name(sample_estimates(), "Maria")   # VARIABLE = LIST - both Marias should match
    assert len(results) == 2                      # assert - checks that 2 estimates matched


def test_search_by_name_ignores_capitals():       # FUNCTION - tests that capital letters do not matter in a search
    results = search_by_name(sample_estimates(), "maria")   # VARIABLE = LIST - a small-letter search should still match
    assert len(results) == 2                      # assert - checks that 2 estimates matched


def test_search_by_name_no_match():               # FUNCTION - tests a search that matches nothing
    results = search_by_name(sample_estimates(), "Zebra")   # VARIABLE = LIST - no customer is named Zebra
    assert results == []                          # assert - checks that the results list is empty


def test_filter_by_status():                      # FUNCTION - tests filtering the list by stage
    results = filter_by_status(sample_estimates(), "Submitted")   # VARIABLE = LIST - only John Smith is Submitted
    assert len(results) == 1                      # assert - checks that 1 estimate matched
    assert results[0]["name"] == "John Smith"     # assert - checks that the match is the right estimate


def test_sort_by_total():                         # FUNCTION - tests sorting from the smallest total to the biggest
    results = sort_by_total(sample_estimates())   # VARIABLE = LIST - the sorted list
    assert results[0]["total"] == 5280            # assert - checks that the smallest total is first
    assert results[2]["total"] == 33000           # assert - checks that the biggest total is last


def test_sort_by_name():                          # FUNCTION - tests sorting A to Z by name
    results = sort_by_name(sample_estimates())    # VARIABLE = LIST - the sorted list
    assert results[0]["name"] == "John Smith"     # assert - checks that J comes before M
    assert results[2]["name"] == "Maria Lopez"    # assert - checks that Lopez comes after Chen


def test_delete_estimate():                       # FUNCTION - tests deleting one estimate by its number
    estimates = sample_estimates()                # VARIABLE = LIST - a fresh list to delete from
    assert delete_estimate(estimates, 2) == True   # assert - checks the delete was accepted
    assert len(estimates) == 2                    # assert - checks that one estimate is gone
    assert estimates[1]["name"] == "Maria Chen"   # assert - checks that the right estimate was removed


def test_delete_estimate_bad_number():            # FUNCTION - tests refusing a delete number that is not on the list
    estimates = sample_estimates()                # VARIABLE = LIST - a fresh list to try on
    assert delete_estimate(estimates, 9) == False   # assert - checks the delete was refused
    assert len(estimates) == 3                    # assert - checks that nothing was deleted


def test_update_customer_info():                  # FUNCTION - tests changing the customer info on one estimate
    estimate = make_estimate("Test", "123 Main St", "555-1234", 40, 50, 2000, 2200, 22, "Roof", 1500, 33000)   # VARIABLE = DICTIONARY - builds one estimate to change
    assert update_customer_info(estimate, "New Name", "999 New St", "555-0000") == True   # assert - checks the change was accepted
    assert estimate["name"] == "New Name"         # assert - checks the record now holds the new name
    assert estimate["address"] == "999 New St"    # assert - checks the record now holds the new address
    assert estimate["phone"] == "555-0000"        # assert - checks the record now holds the new phone number


def test_update_customer_info_rejects_empty():    # FUNCTION - tests refusing an empty new name
    estimate = make_estimate("Test", "123 Main St", "555-1234", 40, 50, 2000, 2200, 22, "Roof", 1500, 33000)   # VARIABLE = DICTIONARY - builds one estimate to try to change
    assert update_customer_info(estimate, "", "999 New St", "555-0000") == False   # assert - checks the change was refused
    assert estimate["name"] == "Test"             # assert - checks the name stayed the same
