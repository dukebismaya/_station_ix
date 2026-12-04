## ============================================================================
## STATION IX — On-Screen Stylized Kinetic Caption Engine (No Textbox)
## Four cinematic visual styles: "cinematic", "tactical", "alert", "intimate"
## ============================================================================

transform kinetic_veil_in:
    alpha 0.0
    easeout_cubic 0.36 alpha 1.0

transform kinetic_slide_left:
    subpixel True
    alpha 0.0
    xoffset -34
    parallel:
        easeout_cubic 0.38 alpha 1.0
    parallel:
        easeout_cubic 0.42 xoffset 0

transform kinetic_rise_center:
    subpixel True
    alpha 0.0
    yoffset 18
    parallel:
        easeout_cubic 0.42 alpha 1.0
    parallel:
        easeout_cubic 0.46 yoffset 0

transform kinetic_alert_punch:
    subpixel True
    alpha 0.0
    zoom 1.06
    parallel:
        easeout_cubic 0.22 alpha 1.0
    parallel:
        easeout_cubic 0.28 zoom 1.0

transform kinetic_prompt_blink:
    alpha 0.0
    pause 0.75
    block:
        ease 0.85 alpha 0.75
        ease 0.85 alpha 0.28
        repeat

screen kinetic_caption(headline, subline="", style_mode="cinematic", accent="#00E5C3", min_wait=0.55, auto_dur=0.0):
    modal True
    zorder 95

    default can_advance = False
    timer min_wait action SetScreenVariable("can_advance", True)

    if auto_dur > 0.0:
        timer auto_dur action Return("done")

    ## Allow smooth click / space / enter advance once reveal safety beat finishes
    if can_advance:
        key "K_SPACE" action Return("done")
        key "K_RETURN" action Return("done")
        key "K_KP_ENTER" action Return("done")
        key "mouseup_1" action Return("done")
    else:
        key "K_SPACE" action NullAction()
        key "K_RETURN" action NullAction()
        key "K_KP_ENTER" action NullAction()
        key "mouseup_1" action NullAction()

    ## ------------------------------------------------------------------------
    ## STYLE 1: TACTICAL TELEMETRY STAMP (Left-aligned HUD Narrative Stamp)
    ## ------------------------------------------------------------------------
    if style_mode == "tactical":
        frame at kinetic_slide_left:
            xpos 92
            yalign 0.78
            xmaximum 1120
            background Solid("#040B14CC")
            padding (28, 22)

            hbox:
                spacing 20
                yalign 0.5
                add Solid(accent, xsize=5, ysize=84) yalign 0.5
                vbox:
                    spacing 6
                    if subline:
                        hbox:
                            spacing 10
                            yalign 0.5
                            add Solid(accent, xsize=8, ysize=8) at ui_pulse_beacon yalign 0.5
                            text subline:
                                substitute False
                                font "fonts/RobotoCondensed-SemiBold.ttf"
                                size 16
                                bold True
                                color accent
                                kerning 3.2
                    text headline:
                        substitute False
                        font "fonts/Exo2-ExtraBold.ttf"
                        size 32
                        color "#F2FAFF"
                        kerning 1.4
                        line_spacing 6
                        slow (getattr(persistent, "text_fx_mode", "dissolve") != "instant")
                        slow_cps 78
                        textshader "dissolve:u__duration=10.0"
                        outlines [(2, "#02060C", 0, 1)]
                    add Solid(accent, xsize=240, ysize=2) at ui_divider_grow

    ## ------------------------------------------------------------------------
    ## STYLE 2: ALERT / BREACH IMPACT STAMP (High-Tension Crimson Flash Banner)
    ## ------------------------------------------------------------------------
    elif style_mode == "alert":
        fixed at kinetic_veil_in:
            add Solid("#0A030894", xsize=1920, ysize=260) yalign 0.5

        vbox at kinetic_alert_punch:
            xalign 0.5
            yalign 0.5
            spacing 14

            hbox:
                xalign 0.5
                spacing 12
                yalign 0.5
                add Solid("#FF3B5C", xsize=10, ysize=10) at ui_alert_beacon yalign 0.5
                text (subline if subline else "STATION IX // CRITICAL TELEMETRY ALERT"):
                    substitute False
                    font "fonts/RobotoCondensed-SemiBold.ttf"
                    size 18
                    bold True
                    color "#FF687F"
                    kerning 4.4
                add Solid("#FF3B5C", xsize=10, ysize=10) at ui_alert_beacon yalign 0.5

            add Solid("#FF3B5C", xsize=520, ysize=2) at ui_divider_grow xalign 0.5

            text headline:
                substitute False
                xalign 0.5
                xmaximum 1440
                textalign 0.5
                font "fonts/Exo2-ExtraBold.ttf"
                size 46
                color "#FFF2F4"
                kerning 4.8
                line_spacing 8
                outlines [(3, "#1C040A", 0, 2)]

            add Solid("#FF3B5C88", xsize=520, ysize=2) at ui_divider_grow xalign 0.5

    ## ------------------------------------------------------------------------
    ## STYLE 3: INTIMATE EMOTIONAL CAPTION (Minimal Floating Romance Overlay)
    ## ------------------------------------------------------------------------
    elif style_mode == "intimate":
        frame at kinetic_rise_center:
            xalign 0.5
            yalign 0.84
            xmaximum 1280
            background Solid("#0509129E")
            padding (42, 22)

            vbox:
                xalign 0.5
                spacing 10
                if subline:
                    text subline:
                        substitute False
                        xalign 0.5
                        font "fonts/RobotoCondensed-SemiBold.ttf"
                        size 15
                        bold True
                        color accent
                        kerning 3.6
                text headline:
                    substitute False
                    xalign 0.5
                    textalign 0.5
                    font "fonts/Exo2-SemiBold.ttf"
                    italic True
                    size 30
                    color "#F6FAFF"
                    line_spacing 8
                    slow (getattr(persistent, "text_fx_mode", "dissolve") != "instant")
                    slow_cps 72
                    textshader "dissolve:u__duration=12.0"
                    outlines [(2, "#02050A", 0, 1)]
                add Solid(accent, xsize=160, ysize=2) at ui_divider_grow xalign 0.5

    ## ------------------------------------------------------------------------
    ## STYLE 4: CINEMATIC FLOATING GRAPHIC-NOVEL NARRATION (Default)
    ## ------------------------------------------------------------------------
    else:
        frame at kinetic_rise_center:
            xalign 0.5
            yalign 0.52
            xmaximum 1380
            background Solid("#040912B8")
            padding (52, 30)

            vbox:
                xalign 0.5
                spacing 12
                if subline:
                    text subline:
                        substitute False
                        xalign 0.5
                        font "fonts/RobotoCondensed-SemiBold.ttf"
                        size 16
                        bold True
                        color accent
                        kerning 3.8
                add Solid(accent, xsize=280, ysize=2) at ui_divider_grow xalign 0.5
                text headline:
                    substitute False
                    xalign 0.5
                    textalign 0.5
                    font "fonts/Exo2-SemiBold.ttf"
                    size 34
                    color "#F0F8FF"
                    line_spacing 9
                    slow (getattr(persistent, "text_fx_mode", "dissolve") != "instant")
                    slow_cps 74
                    textshader "dissolve:u__duration=10.0"
                    outlines [(2, "#02060C", 0, 2)]

    ## Subtle bottom-right advance cue (only when manual click advance is active)
    if auto_dur <= 0.0:
        text "CONTINUE  ▸" at kinetic_prompt_blink:
            xalign 0.96
            yalign 0.94
            font "fonts/RobotoCondensed-SemiBold.ttf"
            size 14
            bold True
            color accent
            kerning 2.6
