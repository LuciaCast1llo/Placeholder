# Each plate supplies a caption, full-size image and the focal point for its crop.
define courtyard_plates = (
    (_("First Snow"), "gallery/dusk.png", .17),
    (_("The Red Scarf"), "gui/courtyard.png", .77),
    (_("After Dark"), "gallery/night.png", .24),
)

define art_albums = (
    (_("Locations"), courtyard_plates),
    (_("Characters"), ()),
    (_("Objects"), (
        (_("The Postcard"), "gallery/postcard.png", .5),
        (_("Red Scarf"), "gallery/scarf.png", .54),
    )),
)
transform plate_focus:
    on hover:
        easeout .19 yoffset -7
    on idle:
        easeout .18 yoffset 0

transform collection_fade:
    on show:
        alpha 0.0
        easeout .28 alpha 1.0
    on hide:
        easein .21 alpha 0.0

style plate_button is winter_button:
    padding (3,3)
    background rime("#527694")
    hover_background rime("#ffcf94")
style plate_caption is winter_label:
    size 36
    color "#e8f3ff"
    hover_color "#ffda98"
    outlines []
style album_note is frost_body:
    color "#adc6de"
    size 25

screen gallery():
    tag menu
    default category = 0
    default page = 0
    $ plates = art_albums[category][1]
    use winter_page(_("Gallery"), "#061631a3", "gallery/night.png")
    vbox:
        align (.5,.5)
        yoffset 48
        spacing 32
        hbox:
            spacing 42
            xalign .5
            at page_in()
            for tab, (title, items) in enumerate(art_albums):
                textbutton title:
                    style "paper_link"
                    selected category == tab
                    action [SetScreenVariable("category",tab), SetScreenVariable("page",0), With(Dissolve(.22))]
        fixed:
            xysize (1640,642)
            if not plates:
                vbox:
                    align (.5,.5)
                    spacing 26
                    at winter_appear(.03)
                    add story_snow xalign .5 at drift_snow
                    text _("Characters") style "frost_section" xalign .5
                    text _("Character portraits will appear here as the story grows.") style "page_hint" xalign .5
            else:
                hbox:
                    xalign .5
                    spacing 32
                    for i, (caption, art, focus_x) in enumerate(plates[page*3:page*3+3]):
                        $ card_w = 798 if len(plates)==2 else 518
                        $ source_w = round(card_w*941/530)
                        $ offset = max(0,min(1672-source_w,round(1672*focus_x-source_w/2)))
                        fixed:
                            xysize (card_w+6,624)
                            at winter_appear(.03 + i*.075)
                            button:
                                style "plate_button"
                                at plate_focus
                                action Show("plate_viewer", first=page*3+i, plates=plates)
                                has vbox
                                fixed:
                                    xysize (card_w,530)
                                    add Transform(art, crop=(offset,0,source_w,941), xysize=(card_w,530))
                                    frame:
                                        background rime("#071b32df")
                                        padding (16,8)
                                        pos (16,16)
                                        text ("%02d" % (page*3+i+1)) size 24 color "#ffda98"
                                frame:
                                    background rime("#071b2af0")
                                    xysize (card_w,88)
                                    padding (20,0)
                                    text caption style "plate_caption" yalign .5
        if len(plates)>3:
            hbox:
                spacing 18
                textbutton _("Previous") style "paper_link" action SetScreenVariable("page",page-1) sensitive page>0
                textbutton _("Next") style "paper_link" action SetScreenVariable("page",page+1) sensitive (page+1)*3<len(plates)
        elif plates:
            hbox:
                spacing 20
                xalign .5
                add story_snow yalign .5
                text _("Select an illustration to view it full screen.") style "page_hint" yalign .5

screen plate_viewer(first, plates):
    modal True
    zorder 170
    default current = first
    default controls = True
    default fit_image = False
    $ crop_width = min(1672, round(941 * config.screen_width / config.screen_height))
    $ caption, art, _focus = plates[current]
    $ previous_plate = [SetScreenVariable("current", (current-1) % len(plates)), With(Dissolve(.28))]
    $ next_plate = [SetScreenVariable("current", (current+1) % len(plates)), With(Dissolve(.28))]
    key "K_LEFT" action previous_plate
    key "K_RIGHT" action next_plate
    key "game_menu" action Hide("plate_viewer")
    key "K_SPACE" action ToggleScreenVariable("controls")
    fixed:
        at collection_fade
        add Solid("#061629")
        button:
            style "button"
            background None
            padding (0,0)
            xfill True
            yfill True
            action ToggleScreenVariable("controls")
            alt _("Toggle controls")
            if fit_image:
                add Transform(art, xysize=(1920,1080)) align (.5,.5)
            else:
                add Transform(art, crop=((1672-crop_width)//2,0,crop_width,941), xysize=(config.screen_width,config.screen_height)) align (.5,.5)
        if controls:
            frame:
                at collection_fade
                background rime("#06192bee")
                padding (36,20)
                xsize 1740
                xalign .5
                yalign 1.0
                yoffset -38
                has hbox
                spacing 24
                text ("%02d / %02d" % (current+1,len(plates))) style "album_note" yalign .5
                text caption style "frost_section" yalign .5 xsize 460
                textbutton _("Previous") style "ice_button" action previous_plate
                textbutton _("Next") style "ice_button" action next_plate
                if config.screen_height > 1080:
                    textbutton (_("Fill") if fit_image else _("Fit")) style "ice_button" action [ToggleScreenVariable("fit_image"), With(Dissolve(.18))]
                textbutton _("Hide UI") style "ice_button" action ToggleScreenVariable("controls")
                textbutton _("Close") style "ice_button" action Hide("plate_viewer")
