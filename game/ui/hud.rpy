## ============================================================================
## STATION IX — Dynamic Auto-Hiding Top Telemetry HUD, Toasts & Title Cards
## ============================================================================

define config.overlay_screens += [ "station_hud" ]

screen alert_overlay():
    zorder 5
    if alert_mode:
        add "images/ui/alert_vignette.png" at alert_vignette_pulse

screen station_hud():
    zorder 90
    if hud_visible and not main_menu:
        $ _hud_state = get_hud_display_state()

        ## Subtle red alert edge pulse when station is on alert
        if alert_mode and _hud_state != "hidden":
            add "images/ui/alert_vignette.png" at alert_vignette_pulse

        ## --------------------------------------------------------------------
        ## REDESIGNED SLEEK MODULAR FLOATING TACTICAL HUD (3 Floating Glass Wings)
        ## Leaves center viewport open so artwork breathes cleanly!
        ## --------------------------------------------------------------------
        if _hud_state == "full":
            ## 1. LEFT WING: Sector Location & Live Alert Beacon
            frame at ui_hud_slide:
                xpos 26
                ypos 16
                xsize 560
                ysize 58
                padding (22, 8)
                background (
                    "images/ui/hud_wing_left_alert.png" if alert_mode else "images/ui/hud_wing_left.png"
                )

                hbox:
                    xfill True
                    yalign 0.5
                    spacing 14

                    if alert_mode:
                        add Solid("#FF3B5C", xsize=9, ysize=9) at ui_alert_beacon yalign 0.5
                    else:
                        add Solid("#00E5C3", xsize=9, ysize=9) at ui_pulse_beacon yalign 0.5

                    vbox:
                        spacing 1
                        yalign 0.5
                        hbox:
                            spacing 10
                            yalign 0.5
                            text ("ALERT // RED CONDITION" if alert_mode else "STATION IX // TELEMETRY"):
                                font "fonts/RobotoCondensed-SemiBold.ttf"
                                size 12
                                bold True
                                kerning 2.4
                                color ("#FF687F" if alert_mode else "#5E96B4")
                            add Solid("#FF5B73" if blackout_active else "#00E5C3", xsize=4, ysize=4) yalign 0.5
                            text get_blackout_str():
                                font "fonts/RobotoCondensed-SemiBold.ttf"
                                size 12
                                bold True
                                kerning 1.8
                                color ("#FF758C" if blackout_active else "#00E5C3")
                        text "[current_location]":
                            font "fonts/Exo2-ExtraBold.ttf"
                            size 16
                            color "#ECF7FF"
                            kerning 1.3

            ## 2. CENTER-RIGHT POD: Ultra-Slim Life Support & Crew Morale Micro-Gauges
            frame at ui_hud_slide:
                xpos 1068
                ypos 16
                xsize 532
                ysize 58
                padding (24, 9)
                background (
                    "images/ui/hud_vitals_pod_alert.png" if alert_mode else "images/ui/hud_vitals_pod.png"
                )

                hbox:
                    xfill True
                    yalign 0.5
                    spacing 22

                    ## O2 Micro-Stack
                    vbox:
                        xsize 222
                        spacing 5
                        yalign 0.5
                        hbox:
                            xfill True
                            text "O2 RESERVES":
                                font "fonts/RobotoCondensed-SemiBold.ttf"
                                size 12
                                bold True
                                kerning 2.2
                                color "#7CA4BE"
                            text "[station_o2]%":
                                xalign 1.0
                                font "fonts/Exo2-ExtraBold.ttf"
                                size 14
                                color o2_status_color()
                        bar:
                            value AnimatedValue(value=station_o2, range=100, delay=0.45)
                            xsize 222
                            ysize 7
                            left_bar Solid(o2_status_color())
                            right_bar Solid("#132535")

                    add Solid("#24486288", xsize=1, ysize=32) yalign 0.5

                    ## Morale Micro-Stack
                    vbox:
                        xsize 218
                        spacing 5
                        yalign 0.5
                        hbox:
                            xfill True
                            text "CREW MORALE":
                                font "fonts/RobotoCondensed-SemiBold.ttf"
                                size 12
                                bold True
                                kerning 2.2
                                color "#7CA4BE"
                            text "[crew_morale]%":
                                xalign 1.0
                                font "fonts/Exo2-ExtraBold.ttf"
                                size 14
                                color morale_status_color()
                        bar:
                            value AnimatedValue(value=crew_morale, range=100, delay=0.45)
                            xsize 218
                            ysize 7
                            left_bar Solid(morale_status_color())
                            right_bar Solid("#132535")

            ## 3. RIGHT WING: Sleek Tactical Datapad & Collapse Chips
            hbox at ui_hud_slide:
                xalign 0.986
                ypos 21
                spacing 10

                $ _unread = unread_count()
                textbutton ("DATAPAD  ({})".format(_unread) if _unread > 0 else "DATAPAD") at ui_pill_hover:
                    style "hud_datapad_button"
                    action Show("datapad")

                textbutton "HIDE" at ui_pill_hover:
                    style "hud_min_button"
                    tooltip "Collapse HUD (Key: T)"
                    action Function(toggle_hud_collapse)

        ## --------------------------------------------------------------------
        ## COMPACT FLOATING CORNER TELEMETRY CHIP (Minimal / User-Collapsed)
        ## --------------------------------------------------------------------
        elif _hud_state == "compact":
            frame at ui_hud_pill_in:
                xalign 0.986
                ypos 16
                xsize 370
                ysize 44
                padding (18, 6)
                background "images/ui/hud_compact_pill.png"

                hbox:
                    xfill True
                    yalign 0.5
                    spacing 14

                    hbox:
                        spacing 8
                        yalign 0.5
                        add Solid("#FF3B5C" if alert_mode else "#00E5C3", xsize=8, ysize=8) at ui_pulse_beacon yalign 0.5
                        text ("O2 {}%".format(station_o2)) size 15 bold True color o2_status_color() kerning 1.4 yalign 0.5

                    $ _unread = unread_count()
                    textbutton ("PAD ({})".format(_unread) if _unread > 0 else "DATAPAD") at ui_pill_hover:
                        style "quick_button"
                        yalign 0.5
                        action Show("datapad")

                    textbutton "SHOW HUD" at ui_pill_hover:
                        xalign 1.0
                        yalign 0.5
                        style "quick_button"
                        action Function(toggle_hud_collapse)


## Sleek Top-Right Sci-Fi Notification Toast
transform toast_anim:
    subpixel True
    alpha 0.0
    xoffset 44
    parallel:
        easeout_cubic 0.24 alpha 1.0
    parallel:
        easeout_cubic 0.26 xoffset 0
    pause 2.6
    parallel:
        ease 0.35 alpha 0.0
    parallel:
        ease 0.35 xoffset 24

screen sci_fi_toast():
    zorder 150
    timer 3.3 action Hide("sci_fi_toast")

    frame at toast_anim:
        xalign 0.98
        ypos 96
        xsize 640
        ysize 56
        padding (24, 12)
        background "images/ui/toast_bg.png"

        hbox:
            yalign 0.5
            spacing 14
            add Solid(toast_accent, xsize=6, ysize=28) yalign 0.5
            text "[toast_message]":
                size 17
                bold True
                color "#F0FAFF"
                kerning 1.4
                yalign 0.5


## Cinematic Episode Title Card (Orbital Reticle Rings + Bokeh — No Green Scan Bar)
transform title_card_fade:
    alpha 0.0
    ease 0.8 alpha 1.0
    pause 2.4
    ease 0.8 alpha 0.0

screen episode_title_card(ep_num="EPISODE 01", ep_title="DEAD SIGNAL", ep_sub="ORBITAL RELAY STATION IX // HYPERION-IV"):
    zorder 140
    modal False

    add Solid("#04080F") at title_card_fade
    add "images/ui/holo_ring_outer.png" at ui_ring_spin_cw(56.0, 0.34), title_card_fade pos (960, 540)
    add "images/ui/holo_ring_inner.png" at ui_ring_spin_ccw(38.0, 0.30), title_card_fade pos (960, 540)
    add "images/ui/bokeh_glow.png" at ui_bokeh_drift(0.32, 0.42, 10.0, 0.28, 1.3)
    add "images/ui/bokeh_glow.png" at ui_bokeh_drift(0.68, 0.62, 11.0, 0.24, 1.1)

    vbox at title_card_fade:
        xalign 0.5
        yalign 0.48
        spacing 16

        text "[ep_num]":
            xalign 0.5
            size 22
            bold True
            color "#00E5C3"
            kerning 6.0

        add Solid("#00E5C3", xsize=280, ysize=2) at ui_divider_grow xalign 0.5

        text "[ep_title]":
            xalign 0.5
            size 76
            bold True
            color "#F4FAFF"
            kerning 11.0
            outlines [(2, "#02060C", 0, 2)]

        text "[ep_sub]":
            xalign 0.5
            size 20
            color "#7CA4BE"
            kerning 4.2


## End-of-Episode Debrief & Choice Telemetry Screen
screen episode_summary_card():
    modal True
    zorder 140

    add "gui/overlay/confirm.png"
    add "images/ui/holo_ring_outer.png" at ui_ring_spin_cw(74.0, 0.22) pos (1580, 220)
    add "images/ui/bokeh_glow.png" at ui_bokeh_drift(0.22, 0.72, 16.0, 0.24, 1.4)

    frame at ui_modal_pop:
        xsize 1320
        ysize 780
        padding (56, 48)
        background "images/ui/datapad_frame.png"

        vbox:
            spacing 22
            xfill True

            hbox:
                spacing 10
                yalign 0.5
                add Solid("#00E5C3", xsize=10, ysize=10) at ui_pulse_beacon yalign 0.5
                text "EPISODE 01 COMPLETE // DEAD SIGNAL" style "sci_label_text" size 18

            text "STATION IX — CYCLE DEBRIEF" style "sci_header_text" size 44
            add Solid("#00E5C355", xfill=True, ysize=2)

            hbox:
                spacing 36
                xfill True

                ## Left card: Station Telemetry
                frame:
                    background Frame("images/ui/card_glass.png", 24, 24)
                    padding (30, 26)
                    xsize 580
                    vbox:
                        spacing 12
                        $ _log_count = len(unlocked_logs)
                        $ _log_total = len(LOGS_DB)
                        $ _ops_cleared = int(mg_signal_solved) + int(mg_o2_solved) + int(mg_neural_solved)
                        $ _decks_explored = len(ep1_visited_decks)
                        $ _reactor_dec = "Preserved Sabotage Evidence" if flag_scrubber_evidence else "Emergency Fast Patch"
                        text "STATION TELEMETRY" style "sci_label_text"
                        add Solid("#00E5C335", xfill=True, ysize=1)
                        text "O2 Reserves Remaining:  [station_o2]%" style "sci_body_text"
                        text "Crew Morale Index:  [crew_morale]%" style "sci_body_text"
                        text "Datapad Logs Recovered:  [_log_count] / [_log_total]" style "sci_body_text"
                        text "Interactive Ops / Bonus Decks:  [_ops_cleared] / 3  |  [_decks_explored] / 2" style "sci_body_text"
                        text "Reactor Decision:  [_reactor_dec]" style "sci_body_text"

                ## Right card: Crew Relationships
                frame:
                    background Frame("images/ui/card_glass.png", 24, 24)
                    padding (30, 26)
                    xfill True
                    vbox:
                        spacing 14
                        $ _elena_tier = relationship_tier(elena_affinity, "elena")
                        $ _kira_tier = relationship_tier(kira_affinity, "kira")
                        $ _tomas_tier = relationship_tier(tomas_trust, "tomas")
                        $ _priya_tier = relationship_tier(priya_trust, "priya")
                        $ _hale_tier = relationship_tier(hale_suspicion, "hale")
                        text "CREW STANDING" style "sci_label_text"
                        add Solid("#00E5C335", xfill=True, ysize=1)
                        text "Dr. Elena Vance:  [_elena_tier] ([elena_affinity])" size 20 color "#4CE8D0"
                        text "Kira Solis:  [_kira_tier] ([kira_affinity])" size 20 color "#FF7B6B"
                        text "Dr. Priya Nair:  [_priya_tier]" size 20 color "#F2B84B"
                        text "Tomas Reyes:  [_tomas_tier] ([tomas_trust])" size 20 color "#7EB8E6"
                        text "Director Marcus Hale:  [_hale_tier]" size 20 color "#E8B858"

            frame:
                background Frame("images/ui/card_glass.png", 24, 24)
                padding (28, 20)
                xfill True
                text "NEXT IN EPISODE 02 — THIN AIR: Oxygen rationing hits 65%, panic erupts in the Mess Hall, and Sub-Deck 0 refuses to stay silent." size 21 color "#B8D8EC" italic True

            hbox:
                xalign 1.0
                spacing 18
                textbutton "OPEN DATAPAD" at ui_pill_hover style "sci_tab_button" action Show("datapad")
                textbutton "RETURN TO MAIN MENU" at ui_pill_hover style "sci_close_button" action MainMenu(confirm=False)
                textbutton "CONTINUE TO EPISODE 02 >>" at ui_pill_hover style "mg_primary_button" action Return("ep2")


## End-of-Episode 2 Debrief & Telemetry Screen
screen episode2_summary_card():
    modal True
    zorder 140

    add "gui/overlay/confirm.png"
    add "images/ui/holo_ring_outer.png" at ui_ring_spin_cw(74.0, 0.22) pos (1580, 220)
    add "images/ui/bokeh_glow.png" at ui_bokeh_drift(0.22, 0.72, 16.0, 0.24, 1.4)

    frame at ui_modal_pop:
        xsize 1320
        ysize 780
        padding (56, 48)
        background "images/ui/datapad_frame.png"

        vbox:
            spacing 22
            xfill True

            hbox:
                spacing 10
                yalign 0.5
                add Solid("#00E5C3", xsize=10, ysize=10) at ui_pulse_beacon yalign 0.5
                text "EPISODE 02 COMPLETE // THIN AIR" style "sci_label_text" size 18

            text "STATION IX — EPISODE 02 DEBRIEF" style "sci_header_text" size 44
            add Solid("#00E5C355", xfill=True, ysize=2)

            hbox:
                spacing 36
                xfill True

                frame:
                    background Frame("images/ui/card_glass.png", 24, 24)
                    padding (30, 26)
                    xsize 580
                    vbox:
                        spacing 12
                        $ _log_count = len(unlocked_logs)
                        $ _log_total = len(LOGS_DB)
                        $ _ep2_ops = int(mg_hack_solved) + int(mg_dampener_solved)
                        $ _rom_str = "Elena Vance" if flag_ep2_kiss_elena else ("Kira Solis" if flag_ep2_kiss_kira else "Strictly Professional")
                        text "STATION TELEMETRY" style "sci_label_text"
                        add Solid("#00E5C335", xfill=True, ysize=1)
                        text "O2 Reserves Remaining:  [station_o2]%" style "sci_body_text"
                        text "Crew Morale Index:  [crew_morale]%" style "sci_body_text"
                        text "Datapad Logs Recovered:  [_log_count] / [_log_total]" style "sci_body_text"
                        text "Episode 2 Systems Cleared:  [_ep2_ops] / 2" style "sci_body_text"
                        text "Deepest Bond:  [_rom_str]" style "sci_body_text"

                frame:
                    background Frame("images/ui/card_glass.png", 24, 24)
                    padding (30, 26)
                    xfill True
                    vbox:
                        spacing 14
                        $ _elena_tier = relationship_tier(elena_affinity, "elena")
                        $ _kira_tier = relationship_tier(kira_affinity, "kira")
                        $ _tomas_tier = relationship_tier(tomas_trust, "tomas")
                        $ _priya_tier = relationship_tier(priya_trust, "priya")
                        $ _hale_tier = relationship_tier(hale_suspicion, "hale")
                        text "CREW STANDING" style "sci_label_text"
                        add Solid("#00E5C335", xfill=True, ysize=1)
                        text "Dr. Elena Vance:  [_elena_tier] ([elena_affinity])" size 20 color "#4CE8D0"
                        text "Kira Solis:  [_kira_tier] ([kira_affinity])" size 20 color "#FF7B6B"
                        text "Dr. Priya Nair:  [_priya_tier]" size 20 color "#F2B84B"
                        text "Tomas Reyes:  [_tomas_tier] ([tomas_trust])" size 20 color "#7EB8E6"
                        text "Director Marcus Hale:  [_hale_tier]" size 20 color "#E8B858"

            frame:
                background Frame("images/ui/card_glass.png", 24, 24)
                padding (28, 20)
                xfill True
                text "COMING IN EPISODE 03 — BREACH PROTOCOL: VANGUARD-IV's boarding shuttles lock onto Docking Bay 04, Specimen Zero opens a channel across the station, and eighty-four lives hang on who controls the airlocks." size 20 color "#B8D8EC" italic True

            hbox:
                xalign 1.0
                spacing 18
                textbutton "OPEN DATAPAD" at ui_pill_hover style "sci_tab_button" action Show("datapad")
                textbutton "RETURN TO MAIN MENU" at ui_pill_hover style "sci_close_button" action MainMenu(confirm=False)
                textbutton "WATCH EPISODE CREDITS >>" at ui_pill_hover style "mg_primary_button" action Return("credits")
