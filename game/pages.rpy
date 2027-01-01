# The header and back action stay in one place while content has its own layout.
transform page_in(delay=0.0):
    alpha 0.0 yoffset 20
    pause delay
    easeout .36 alpha 1.0 yoffset 0

transform page_slide:
    alpha .0 xoffset -32
    easeout .42 alpha 1.0 xoffset 0

transform print_arrive(delay):
    alpha 0.0 yoffset 22
    pause delay
    easeout .38 alpha 1.0 yoffset 0

transform card_pop:
    on show:
        alpha 0.0 yoffset 18
        easeout .20 alpha 1.0 yoffset 0
    on hide:
        easein .14 alpha 0.0 yoffset 8

style paper_title is frost_heading:
    size 72
    color "#edf7ff"

style paper_link is winter_button:
    padding (10,12)
style paper_link_text is winter_label:
    # Each design pixel is 1/12 em. Keep strokes and gaps on whole pixels.
    size 36
    color "#d7eafa"
    selected_color "#ffbda0"
    selected_hover_color "#ffda98"
    hover_color "#ffda98"
    outlines [(0,"#041323",2,3)]

style page_hint is album_note:
    color "#e3effb"
    outlines [(1,"#041324",1,2)]

screen winter_page(title, tint="#051427a0", art=None):
    if art:
        add Transform(art, xysize=(config.screen_width,config.screen_height),fit="cover") align (.5,.5)
    else:
        add gui.main_menu_background
    add Solid(tint)
    timer .05 action Play("menu_arrival","<volume 0.45>audio/ui_arrive.wav")
    if title:
        hbox:
            pos (100,64)
            spacing 25
            at page_slide
            add story_snow yalign .5 at drift_snow
            text title style "paper_title"
    button:
        style "paper_link"
        xalign 1.0 xoffset -92 ypos 73
        action Return()
        text _("Return"):
            style "paper_link_text"
            color "#ffcaab"
            hover_color "#ffebbe"
            at winter_lift
    if main_menu:
        key "game_menu" action ShowMenu("main_menu")
    else:
        frame:
            background rime("#031325e0")
            padding (30,4)
            xalign .5
            ypos config.screen_height-93
            at page_in(.15)
            hbox:
                spacing 22
                style_prefix "paper"
                textbutton _("History") style "paper_link" action ShowMenu("history")
                textbutton _("Save") style "paper_link" action ShowMenu("save")
                textbutton _("Load") style "paper_link" action ShowMenu("load")
                textbutton _("Options") style "paper_link" action ShowMenu("preferences")
                textbutton _("Help") style "paper_link" action ShowMenu("help")
                textbutton _("About") style "paper_link" action ShowMenu("about")
                if _in_replay:
                    textbutton _("End Replay") style "paper_link" action EndReplay(confirm=True)
                else:
                    textbutton _("Main Menu") style "paper_link" action MainMenu()
                textbutton _("Quit") style "paper_link" action Quit(confirm=True)
