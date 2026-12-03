## ============================================================================
## STATION IX — Diegetic Top Telemetry HUD, Alert Overlay, Toasts & Title Cards
## ============================================================================

define config.overlay_screens += [ "station_hud" ]

screen alert_overlay():
    zorder 5
    if alert_mode:
        add "images/ui/alert_vignette.png" at alert_vignette_pulse

screen station_hud():
    zorder 90
    if hud_visible and not main_menu:
        ## Subtle red alert edge pulse when station is on alert
        if alert_mode:
            add "images/ui/alert_vignette.png" at alert_vignette_pulse

        frame at ui_hud_slide:
            xalign 0.5
            ypos 16
            xsize 1840
            ysize 68
            padding (28, 10)
            background (
                "images/ui/hud_bar_alert.png" if alert_mode else "images/ui/hud_bar.png"
            )

            hbox:
                xfill True
                yalign 0.5
                spacing 26

                ## Left: Location & Pulsing Status Beacon
                hbox:
                    yalign 0.5
                    spacing 12
                    add Solid("#FF3B5C" if alert_mode else "#00E5C3", xsize=10, ysize=10) at ui_pulse_beacon yalign 0.5
                    vbox:
                        spacing 0
                        text "STATION IX // ORBITAL TELEMETRY" size 12 color "#6C92AC" kerning 2.2
                        text "[current_location]" size 17 bold True color "#E8F6FF" kerning 1.4

                ## Center-Left: Blackout Countdown Badge
                frame:
                    background Solid("#320B16E6" if blackout_active else "#0A2230E0")
                    padding (18, 7)
                    yalign 0.5
                    hbox:
                        spacing 8
                        yalign 0.5
                        if blackout_active:
                            add Solid("#FF3B5C", xsize=7, ysize=7) at ui_pulse_beacon yalign 0.5
                        text get_blackout_str():
                            size 16
                            bold True
                            kerning 1.8
                            color ("#FF687F" if blackout_active else "#00E5C3")

                ## Center-Right: O2 Reserves Segmented Gauge
                hbox:
                    yalign 0.5
                    spacing 10
                    text "O2" size 16 bold True color o2_status_color() kerning 1.6 yalign 0.5
                    bar:
                        value StaticValue(station_o2, 100)
                        xsize 160
                        ysize 16
                        yalign 0.5
                        left_bar Solid(o2_status_color())
                        right_bar Solid("#122434")
                    text "[station_o2]%" size 16 bold True color "#EBF6FF" yalign 0.5

                ## Morale Gauge
                hbox:
                    yalign 0.5
                    spacing 10
                    text "MORALE" size 15 bold True color morale_status_color() kerning 1.6 yalign 0.5
                    bar:
                        value StaticValue(crew_morale, 100)
                        xsize 125
                        ysize 16
                        yalign 0.5
                        left_bar Solid(morale_status_color())
                        right_bar Solid("#122434")
                    text "[crew_morale]%" size 16 bold True color "#DCEAF6" yalign 0.5

                ## Right: Interactive Station Datapad Trigger
                hbox:
                    xalign 1.0
                    yalign 0.5
                    spacing 10
                    $ _unread = unread_count()
                    textbutton ("DATAPAD  ({})".format(_unread) if _unread > 0 else "DATAPAD") at ui_pill_hover:
                        style "hud_datapad_button"
                        action Show("datapad")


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


## Cinematic Episode Title Card
transform title_card_fade:
    alpha 0.0
    ease 0.8 alpha 1.0
    pause 2.4
    ease 0.8 alpha 0.0

screen episode_title_card(ep_num="EPISODE 01", ep_title="DEAD SIGNAL", ep_sub="ORBITAL RELAY STATION IX // HYPERION-IV"):
    zorder 140
    modal False

    add Solid("#04080F") at title_card_fade
    add "images/ui/scan_bar.png" at ui_scan_sweep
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

        add Solid("#00E5C3", xsize=260, ysize=2) xalign 0.5

        text "[ep_title]":
            xalign 0.5
            size 76
            bold True
            color "#F4FAFF"
            kerning 11.0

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
    add "images/ui/scanlines.png"
    add "images/ui/scan_bar.png" at ui_scan_sweep

    frame at ui_modal_pop:
        xsize 1320
        ysize 780
        padding (56, 48)
        background "images/ui/datapad_frame.png"

        vbox:
            spacing 24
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
                        spacing 14
                        $ _log_count = len(unlocked_logs)
                        $ _reactor_dec = "Preserved Sabotage Evidence" if flag_scrubber_evidence else "Emergency Fast Patch"
                        text "STATION TELEMETRY" style "sci_label_text"
                        add Solid("#00E5C335", xfill=True, ysize=1)
                        text "O2 Reserves Remaining:  [station_o2]%" style "sci_body_text"
                        text "Crew Morale Index:  [crew_morale]%" style "sci_body_text"
                        text "Datapad Logs Recovered:  [_log_count] / 6" style "sci_body_text"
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
                        $ _hale_tier = relationship_tier(hale_suspicion, "hale")
                        text "CREW STANDING" style "sci_label_text"
                        add Solid("#00E5C335", xfill=True, ysize=1)
                        text "Dr. Elena Vance:  [_elena_tier] ([elena_affinity])" size 21 color "#4CE8D0"
                        text "Kira Solis:  [_kira_tier] ([kira_affinity])" size 21 color "#FF7B6B"
                        text "Tomas Reyes:  [_tomas_tier] ([tomas_trust])" size 21 color "#7EB8E6"
                        text "Director Marcus Hale:  [_hale_tier]" size 21 color "#E8B858"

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
