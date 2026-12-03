## ============================================================================
## STATION IX — Custom Sci-Fi Visual Theme & Reusable Styles
## ============================================================================

init -1 python:
    def play_ui_hover():
        if renpy.loadable("audio/sfx/ui_hover.wav"):
            renpy.sound.play("audio/sfx/ui_hover.wav")

    def play_ui_click():
        if renpy.loadable("audio/sfx/ui_click.wav"):
            renpy.sound.play("audio/sfx/ui_click.wav")

## Reusable Sci-Fi Typography & Button Styles
style sci_header_text:
    font "fonts/Exo2-ExtraBold.ttf"
    color "#EBF6FF"
    size 34
    kerning 3.4
    outlines [(1, "#040A12", 0, 1)]

style sci_sub_text:
    font "fonts/RobotoCondensed-SemiBold.ttf"
    color "#7CA4BE"
    size 17
    kerning 2.4

style sci_label_text:
    font "fonts/RobotoCondensed-SemiBold.ttf"
    color "#00E5C3"
    size 16
    kerning 2.4

style sci_value_text:
    font "fonts/Exo2-ExtraBold.ttf"
    color "#F0F8FF"
    size 20
    kerning 1.2

style sci_body_text:
    font "fonts/Exo2-SemiBold.ttf"
    color "#D5E4F0"
    size 22
    line_spacing 7

style sci_tab_button:
    idle_background Frame("images/ui/pill_idle.png", 12, 12)
    hover_background Frame("images/ui/pill_hover.png", 12, 12)
    selected_idle_background Frame("images/ui/page_selected.png", 12, 12)
    selected_hover_background Frame("images/ui/page_selected.png", 12, 12)
    padding (24, 11)
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/ui_click.wav"

style sci_tab_button_text:
    color "#85A8C0"
    hover_color "#78FFEE"
    selected_color "#FFFFFF"
    size 18
    bold True
    kerning 2.0

style sci_list_button:
    idle_background Frame("images/ui/card_glass.png", 20, 20)
    hover_background Frame("images/ui/pill_hover.png", 16, 16)
    selected_idle_background Frame("images/ui/nav_selected.png", 16, 16)
    selected_hover_background Frame("images/ui/nav_selected.png", 16, 16)
    xfill True
    padding (22, 14)
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/ui_click.wav"

style sci_close_button:
    idle_background Solid("#24101AE0")
    hover_background Solid("#5E182CE8")
    padding (22, 11)
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/ui_click.wav"

style sci_close_button_text:
    color "#FF7A8F"
    hover_color "#FFFFFF"
    size 17
    bold True
    kerning 2.2

style hud_datapad_button:
    idle_background Frame("images/ui/pill_idle.png", 12, 12)
    hover_background Frame("images/ui/pill_hover.png", 12, 12)
    padding (22, 9)
    hover_sound "audio/sfx/ui_hover.wav"
    activate_sound "audio/sfx/datapad_open.wav"

style hud_datapad_button_text:
    color "#00E5C3"
    hover_color "#FFFFFF"
    size 16
    bold True
    kerning 2.2
