# The title menu has its own styling; in-game navigation remains independent.
init python:
    renpy.music.register_channel("menu_arrival", mixer="sfx", loop=False)
    renpy.register_shader("courtyard.shade", variables="""
        uniform vec2 u_model_size;
        in vec4 a_position;
        out float v_shade_x;
    """, vertex_300="""
        v_shade_x = a_position.x / u_model_size.x;
    """, fragment_300="""
        fragment_color *= .65 * (1.0 - smoothstep(.0, 1.0, v_shade_x));
    """)

transform winter_shade:
    mesh True
    shader "courtyard.shade"

transform winter_appear(delay):
    alpha 0.0 yoffset 15
    pause delay
    easeout .42 alpha 1.0 yoffset 0

transform winter_lift:
    on hover:
        easeout .14 yoffset -6 xoffset 8
    on idle:
        easeout .16 yoffset 0 xoffset 0

style winter_button is button:
    background None
    padding (0, 0)
    hover_sound "audio/ui_hover.wav"
    activate_sound "audio/ui_press.wav"

style winter_label is text:
    font "gui/courtyard_caps.ttf"
    size 60
    antialias False
    color "#dfecfa"
    hover_color "#ffda98"
    outlines [(0, "#081729db", 4, 5)]

screen winter_buttons():
    default pressed = None
    $ entries = [
        (_("New Game"), Start()),
        (_("Chapter Select"), ShowMenu("chapters")),
        (_("Load Game"), ShowMenu("load")),
        (_("Gallery"), ShowMenu("gallery")),
        (_("Options"), ShowMenu("preferences")),
        (_("About"), ShowMenu("about")),
    ]
    if renpy.variant("pc") or (renpy.variant("web") and not renpy.variant("mobile")):
        $ entries = entries + [(_("Help"), ShowMenu("help"))]
    if renpy.variant("pc"):
        $ entries = entries + [(_("Quit"), Quit(confirm=True))]

    add Solid("#041424", xysize=(850,config.screen_height)) at winter_shade
    timer .08 action Play("menu_arrival", "audio/ui_arrive.wav")

    for i, (caption, target) in enumerate(entries):
        fixed:
            pos (110, (config.screen_height-500)//2 + i*80)
            xysize (630, 80)
            at winter_appear(.08 + i*.075)
            button:
                style "winter_button"
                ysize 76
                action If(pressed is None, SetLocalVariable("pressed", i), NullAction())
                text caption:
                    style "winter_label"
                    yalign .5
                    at winter_lift
                    if pressed == i:
                        color "#fff5dc"
                        hover_color "#fff5dc"
                        yoffset 6
                        outlines [(0, "#613b32", 1, 1)]
                    elif i == 0:
                        color "#ffbfad"
                    elif caption == _("Quit"):
                        color "#afc4db"

    if pressed is not None:
        timer .12 action [SetLocalVariable("pressed", None), entries[pressed][1]]
