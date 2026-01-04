# COMP1405 F25 - Assignment 1
# Student name: YOUR NAME HERE
# Student number: 101377140  <-- change to your own student number

import portfolio_game_base_module_for_101377140 as game

# ---- CONSTANTS YOU SHOULD CUSTOMISE ----
GAME_TITLE = "Rhythm Road Trip"   # change to the exact title you chose in Brightspace
STUDENT_NUMBER = 101377140        # change to your real student number

# === SUPPLY INFORMATION (edit these to match your Rough Work quiz) ===
supply1_name = "Fuel for tour bus"
supply1_cost = 5.50   # dollars per unit

supply2_name = "Snacks for the band"
supply2_cost = 2.75   # dollars per unit

supply3_name = "Merchandise (t-shirts)"
supply3_cost = 12.00  # dollars per unit
# If your quiz had more types, you can copy the pattern below by hand
# but DO NOT use loops or lists.


def main():
    # ===============================================================
    # 1. TITLE SCREEN
    # ===============================================================

    # open 640x480 window with the game name as the caption
    game.open_window(GAME_TITLE)

    # set background colour to "taupe" (72, 60, 50)
    game.fill_window(72, 60, 50)

    # draw a tight border rectangle around where the title text will be
    # rect = (x, y, width, height)
    title_rect = (120, 120, 400, 80)
    # use a contrasting colour similar to the red example (heath: 84,16,18)
    game.draw_rect(title_rect, (84, 16, 18), 6)

    # draw the game title text, centered horizontally at y = 160
    game.draw_text((255, 255, 255), GAME_TITLE, 160)

    # keep the window open for 4 seconds (400 hundredths of a second)
    game.hold_window(400)

    # ===============================================================
    # 2. INTRODUCTORY TEXT ON THE TERMINAL
    # ===============================================================
    print("\n=== Welcome to the game ===")
    print(f"In {GAME_TITLE}, you lead a travelling music group on a long tour.")
    print("You must manage supplies carefully so the band can finish the journey.\n")

    # simple explanation using a string and an f-string
    data_type_example = "string"
    print(f"The variable 'data_type_example' holds a {data_type_example} value.")

    # ===============================================================
    # 3. GET NAMES FOR THE FIVE PARTY MEMBERS
    #    (no loops, no lists, each name in its own variable)
    # ===============================================================
    print("\n=== Party setup ===")

    leader_name = input("Enter the name of the party leader: ")
    print(f"Party leader: {leader_name}")

    member2_name = input("Enter the name of party member 2: ")
    print(f"Party member 2: {member2_name}")

    member3_name = input("Enter the name of party member 3: ")
    print(f"Party member 3: {member3_name}")

    member4_name = input("Enter the name of party member 4: ")
    print(f"Party member 4: {member4_name}")

    member5_name = input("Enter the name of party member 5: ")
    print(f"Party member 5: {member5_name}")

    # ===============================================================
    # 4. ARITHMETIC PIPELINE FOR BUYING INITIAL SUPPLIES
    # ===============================================================

    # starting currency is the student number
    currency = float(STUDENT_NUMBER)
    bill_so_far = 0.0

    print("\n=== Supply purchase phase ===")
    print(f"Your starting tour budget is ${currency:.2f}.\n")

    # ---- SUPPLY 1 ----
    print(f"{supply1_name} costs ${supply1_cost:.2f} per unit.")
    supply1_units_str = input("How many units would you like to buy? ")
    supply1_units = int(supply1_units_str)

    supply1_total = supply1_units * supply1_cost
    bill_so_far = bill_so_far + supply1_total
    currency = currency - supply1_total

    print(f"You spent ${supply1_total:.2f} on {supply1_name}.")
    print(f"Bill so far: ${bill_so_far:.2f}")
    print(f"Currency remaining: ${currency:.2f}\n")

    # ---- SUPPLY 2 ----
    print(f"{supply2_name} costs ${supply2_cost:.2f} per unit.")
    supply2_units_str = input("How many units would you like to buy? ")
    supply2_units = int(supply2_units_str)

    supply2_total = supply2_units * supply2_cost
    bill_so_far = bill_so_far + supply2_total
    currency = currency - supply2_total

    print(f"You spent ${supply2_total:.2f} on {supply2_name}.")
    print(f"Bill so far: ${bill_so_far:.2f}")
    print(f"Currency remaining: ${currency:.2f}\n")

    # ---- SUPPLY 3 ----
    print(f"{supply3_name} costs ${supply3_cost:.2f} per unit.")
    supply3_units_str = input("How many units would you like to buy? ")
    supply3_units = int(supply3_units_str)

    supply3_total = supply3_units * supply3_cost
    bill_so_far = bill_so_far + supply3_total
    currency = currency - supply3_total

    print(f"You spent ${supply3_total:.2f} on {supply3_name}.")
    print(f"Bill so far: ${bill_so_far:.2f}")
    print(f"Currency remaining: ${currency:.2f}\n")

    # If you had more supplies in the Rough Work quiz, you can copy this
    # pattern for supply4, supply5, etc. Do not use loops.

    print("Initial shopping complete!")
    print(f"Total bill for supplies: ${bill_so_far:.2f}")
    print(f"Money left for the rest of the tour: ${currency:.2f}")
    print("\nThank you for playing the first chapter of the portfolio game.")


# ---------------------------------------------------------------
# Call main() at the bottom of the file
# ---------------------------------------------------------------
main()
