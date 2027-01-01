# ADV dialogue, input and choices share a scalable pixel border.
init -2 python:
    def frost_panel(fill, edge, accent):
        return rime(Frame(Composite((96, 48),
            (0, 0), Solid(fill, xysize=(96, 48)),
            (0, 0), Solid(edge, xysize=(96, 3)),
            (0, 0), Solid(accent, xysize=(46, 5)),
            (0, 3), Solid(edge, xysize=(2, 45)),
            (94, 3), Solid(edge, xysize=(2, 45)),
            (0, 46), Solid(edge, xysize=(96, 2))),
            47, 10, 10, 8))

    def winter_mark(rows, color, unit=3):
        parts = []
        for y, row in enumerate(rows):
            for x, bit in enumerate(row):
                if bit == "#":
                    parts.extend([(x*unit, y*unit), Solid(color, xysize=(unit,unit))])
        return Composite((len(rows[0])*unit, len(rows)*unit), *parts)

define story_snow = winter_mark((
    ".....#.....",
    "...#.#.#...",
    "....###....",
    ".#...#...#.",
    "..#..#..#..",
    "###########",
    "..#..#..#..",
    ".#...#...#.",
    "....###....",
    "...#.#.#...",
    ".....#....."), "#c7e4f9")
define story_next = winter_mark((
    "##.....##",
    "###...###",
    ".###.###.",
    "..#####..",
    "...###...",
    "....#...."), "#ffd39b", 4)

transform story_wait:
    alpha .65
    ease 1.05 alpha 1.0 yoffset 5
    ease 1.05 alpha .65 yoffset 0
    repeat

# Ren'Py calls this only when the line has finished appearing.
screen ctc():
    if renpy.get_screen("say"):
        add story_next pos (1694, config.screen_height-166) at story_wait

screen story_divider():
    add Solid("#48647f", xysize=(2,21)) yalign .5

style story_window is empty:
    xalign .5
    ypos config.screen_height-110
    yanchor 1.0
    xsize 1640
    padding (0,0)
    background None

style story_panel is empty:
    background frost_panel("#071d32ed", "#6991b1", "#ffae91")
    foreground Composite((1640, 110),
        (36, 44), story_snow)
    xsize 1640
    yminimum 146
    padding (104,38,96,44)

style story_controls is empty:
    background rime("#06182aee")
    xalign .5
    ypos config.screen_height-100
    xysize (1640,68)
    padding (0,0)

init offset = 2
style quick_menu:
    align (.5,.5)
    spacing 22
style quick_button is winter_button:
    clear
    padding (10,12)
style quick_button_text is winter_label:
    clear
    size 24
    color "#c5daef"
    hover_color "#ffda98"
    selected_color "#ffaf98"
    selected_hover_color "#ffda98"
    insensitive_color "#718ba2"
    outlines [(0,"#041323",2,2)]

style choice_button is winter_button:
    xsize 960
    padding (54,25)
    background frost_panel("#091f35f5", "#759cbc", "#afd3ec")
    hover_background frost_panel("#1f4059fa", "#f7c784", "#ffaf98")
    insensitive_background rime("#0b2031cd")
    xalign .5

style choice_button_text is frost_body:
    size 34
    xalign .5
    textalign .5
    hover_color "#ffda98"
    insensitive_color "#8297ac"
