# Label, caption and artwork. A third outcome fits the same junction.
define postcard_routes = (
    ("postcard_read", _("Turn it over"), "gallery/postcard.png"),
    ("postcard_leave", _("Leave it alone"), "gallery/night.png"),
)

transform panel_arrive:
    xoffset 24 alpha .45
    easeout .32 xoffset 0 alpha 1.0

transform drift_snow:
    ease 1.6 yoffset -5 alpha .64
    ease 1.6 yoffset 0 alpha 1.
    repeat

transform thread_grow(delay):
    alpha 0.0 xzoom .01
    pause delay
    alpha 1.0
    easeout .26 xzoom 1.0

transform path_glint:
    alpha .0
    pause .48
    block:
        xoffset 0 alpha 0.
        linear .35 alpha .9 xoffset 36
        linear .85 xoffset 146
        linear .4 alpha 0. xoffset 184
        pause 1.8
        repeat

define frost_corner = winter_mark((
    "###########..###...#",
    "######...#..........",
    "###..##.............",
    "##....#.............",
    "#..#................",
    "#...#...............",
    "#...................",
    "....................",
    "#..................."), "#9bc5dfa6", 4)

screen route_card(caption, art, dest, unlocked, delay):
    fixed:
        xysize (440,264)
        at winter_appear(delay)
        if unlocked:
            button:
                style "plate_button"
                at plate_focus
                action Start(dest)
                has vbox
                $ detail = (677,419,820,332) if dest == "postcard_read" else (0,177,1672,676)
                add Transform(art, crop=detail, xysize=(434,176))
                frame:
                    xysize (434,82)
                    background rime("#122d46")
                    padding (16,0)
                    text caption style "plate_caption" size 36 yalign .5
        else:
            frame:
                xysize (440,264)
                padding (2,2)
                background rime("#3d607b")
                fixed:
                    add rime("#040f1c")
                    add frost_corner
                    add Transform(frost_corner,rotate=180,rotate_pad=False) align (1.,1.)
                    text "?" color "#a8ccdf" size 65 align (.5,.5) at drift_snow

screen chapters():
    tag menu
    $ reached = renpy.seen_label("first_light")
    use winter_page(_("Chapter Select"), "#04142580")
    $ mid = config.screen_height//2
    text _("Chapter One") style "frost_section" pos (102,167) outlines [(0,"#07152b",2,3)] at page_in(.07)
    add Solid("#ffcf91" if reached else "#93aec9") pos (538,mid-2) xysize (202,4) at thread_grow(.12)
    if reached:
        add Solid("#fff6d5") pos (542,mid-4) xysize (12,8) at path_glint
    fixed:
        pos (98,mid-132)
        xysize (440,264)
        use route_card(_("Paper Stars"),"art/home/sleep.png","start",True,.02)
    fixed:
        pos (740,mid-132)
        xysize (440,264)
        use route_card(_("First Light"),"art/home/wake.png","morning_bookmark",reached,.21)
    text _("Select an open scene to replay it.") style "page_hint" xalign .5 ypos config.screen_height-102 at page_in(.43)
