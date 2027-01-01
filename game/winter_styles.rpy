style frost_heading is winter_label:
    size 60
    outlines [(0, "#041323", 3, 4)]
style frost_section is winter_label:
    size 36
    color "#ffcd9c"
    outlines []
style frost_body is default:
    size 30
    color "#dfecfa"
style frost_nav_button is winter_button:
    ysize 59
style frost_nav_button_text is winter_label:
    size 48
    yalign .5
    selected_color "#ffbfad"
    selected_hover_color "#ffda98"
    insensitive_color "#8096ac"
style ice_button is winter_button:
    background rime("#203f5b")
    selected_background rime("#d3e6f4")
    hover_background rime("#ffda98")
    selected_hover_background rime("#ffda98")
    padding (24,12)
    xminimum 145
style ice_button_text is frost_body:
    size 28
    xalign .5
    selected_color "#10253d"
    hover_color "#10253d"
    selected_hover_color "#10253d"
style frost_bar is bar:
    xsize 550
    ysize 22
    left_bar "#87b8d7"
    right_bar "#264764"
    hover_left_bar "#ffcc94"
    thumb Solid("#eaf5ff",xysize=(12,22))
    thumb_offset 6
    left_gutter 6
    right_gutter 6
style frost_vscrollbar is vscrollbar:
    xsize 8
    base_bar "#27435d"
    thumb "#91b8d7"
    hover_thumb "#ffda98"
    unscrollable "hide"
style frost_save is winter_button:
    xysize (408,274)
    padding (12,12)
    background rime("#17344c")
    hover_background rime("#416383")
    insensitive_background rime("#122d46")

# These styles extend the existing Ren'Py screens after their defaults load.
init offset = 2
style page_label_text:
    color "#ffcd9c"
    size 30
style page_button:
    background None
    hover_background rime("#284967")
    padding (15,4)
    hover_sound "audio/ui_hover.wav"
    activate_sound "audio/ui_press.wav"
style page_button_text:
    size 27
    color "#b4cee6"
    selected_color "#ffbfad"
    hover_color "#ffda98"
    insensitive_color "#657c93"
style help_button is ice_button:
    clear
    xmargin 6
style help_button_text is ice_button_text:
    clear
style help_text is frost_body:
    size 28
    xmaximum 855
style help_label_text:
    color "#ffce9d"
    size 28
style history_text:
    xpos 238
    xsize 970
    min_width 970
    color "#dfecfa"
    size 30
style history_name:
    xpos 214
    xsize 205
style history_name_text:
    min_width 200
    color "#ffcd9c"
    size 29
style history_label_text:
    color "#a8c3d9"
style notify_frame:
    background rime("#0a2036ed")
    padding (32,15)
style notify_text:
    color "#dfecfa"
style skip_frame:
    background rime("#0a2036ed")
    padding (32,15)
style skip_text:
    color "#ffda98"
