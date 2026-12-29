# Temporary scene for testing dialogue and choices.
define demo_player = Character(_("Me"))

label start:
    stop music fadeout 2.0
    scene expression gui.main_menu_background
    demo_player "There's a postcard on my desk. It's dated tomorrow."

    menu:
        "Turn it over":
            "Three words in my own handwriting. “We made it.”"

        "Leave it alone":
            "I turn away. Behind me, paper rustles."

    "End of the test scene."
    return
