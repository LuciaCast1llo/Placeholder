define mom = Character(_("Mom"))
define deny = Character(_("Denelyn"))

init python:
    renpy.music.register_channel("roomtone", mixer="sfx", loop=True, stop_on_mute=False)
    renpy.register_shader("courtyard.eyelids", variables="""
        uniform float u_opening;
        uniform vec2 u_model_size;
        in vec4 a_position;
        out vec2 v_lid;
    """, vertex_300="""
        v_lid = a_position.xy / u_model_size * 2.0 - 1.0;
    """, fragment_300="""
        float x = v_lid.x;
        float y = v_lid.y - .06 + .035*x;
        float arc = 1.0 - .38*x*x;
        float top = -1.32*u_opening*arc;
        float bottom = .86*u_opening*arc;
        float shade = smoothstep(-.075,.075,max(top-y, y-bottom));
        fragment_color.rgb = mix(fragment_color.rgb, vec3(.006,.011,.025),shade);
    """)

transform morning_focus:
    mesh True
    shader "courtyard.eyelids"
    u_opening -.12
    blur 14
    easeout 1.05 u_opening .35 blur 9
    pause .24
    easein .32 u_opening -.12
    pause .13
    easeout 1.68 u_opening 2.1 blur 0

label start:
    stop music fadeout 1.5
    play roomtone "audio/winter_room.ogg" fadein 2.0
    window hide
    scene bg home sleep
    with Dissolve(1.0)
    "In my dream, I’m trying to fold a star."
    "I’ve got the little paper pentagon between my fingers. All I have to do is pinch the corners."
    play sound "audio/door.ogg"
    "Somewhere, a door clicks open. I lose count."
    mom "Deny?{w=.45} Deny, sweetheart, come on. Wake up."
    "Mom’s slippers scuff across the parquet. I keep my eyes shut."
    "I’ve made one small tactical mistake."
    "Both my feet are sticking out from under the blanket."
    play sound "audio/blanket.ogg"
    "She tickles the soles of my feet, just once. I yank my knees up to my chin."
    deny "Mom!{w=.3} I was awake."
    mom "Of course you were."
    "I can hear her smiling."
    jump first_light

label morning_bookmark:
    stop music fadeout 1.0
    play roomtone "audio/winter_room.ogg" fadein 1.0
    scene black
    jump first_light

label first_light:
    window hide
    play music "audio/first_light.ogg" fadein 2.2
    if preferences.transitions and not renpy.is_skipping():
        $ morning_controls = quick_menu
        $ quick_menu = False
        scene black
        with Dissolve(.45)
        scene bg home wake at morning_focus
        pause 3.42
        $ quick_menu = morning_controls
    scene bg home wake
    with None
    "The radiator ticks beside my pillow. A little square of light catches on the curtain."
    "My head’s buzzing. The last time I checked my phone, it was 1:30 a.m."
    "I’d promised myself I’d go to bed as soon as I finished that page of notes."
    "By the time I did, I’d folded six stars out of the margin."
    mom "Want me to give you another five minutes?"
    "I almost say yes."
    "Two more days of classes before my first-semester exams at college."
    "On my calendar, I’ve circled New Year’s Eve in gold. Every date between now and then is in red."
    "Today’s my last chance to ask about anything I still don’t understand."
    "I’ve got a whole page of questions. I even numbered them."
    "Somehow, every time I raise my hand, I end up smoothing my hair instead."
    deny "No. I need to go in today."
    mom "All right, sweetheart. I’ll put the kettle on."
    "There’s a tiny paper star caught in the fold of my blanket. One of its points is flat."
    "I pinch it back into shape."
    "Maybe I’ll start with number three."
    window hide
    stop roomtone fadeout 1.8
    stop music fadeout 2.0
    scene black
    with Dissolve(2.0)
    return

# Keep the original demo labels available to older saves.
# Temporary scene for testing dialogue and choices.
define demo_player = Character(_("Me"))

label postcard_demo:
    stop music fadeout 2.0
    scene expression gui.main_menu_background
    demo_player "There's a postcard on my desk. It's dated tomorrow."

    jump postcard_choice

label postcard_bookmark:
    stop music fadeout 2.0
    scene expression gui.main_menu_background
    jump postcard_choice

label postcard_choice:
    menu:
        "Turn it over":
            jump postcard_read
        "Leave it alone":
            jump postcard_leave

label postcard_read:
    stop music fadeout 2.0
    scene expression gui.main_menu_background
    "Three words in my own handwriting. “We made it.”"
    jump postcard_end

label postcard_leave:
    stop music fadeout 2.0
    scene expression gui.main_menu_background
    "I turn away. Behind me, paper rustles."
    jump postcard_end

label postcard_end:
    "End of the test scene."
    return
