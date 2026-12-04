## ============================================================================
## STATION IX — Interactive Station Datapad Overlay (Logs, Dossiers, Decks)
## ============================================================================

screen datapad():
    modal True
    zorder 160

    key "K_ESCAPE" action Hide("datapad")
    key "K_TAB" action Hide("datapad")

    add "gui/overlay/confirm.png"
    add "images/ui/bokeh_glow.png" at ui_bokeh_drift(0.18, 0.30, 18.0, 0.20, 1.3)
    add "images/ui/bokeh_glow.png" at ui_bokeh_drift(0.84, 0.72, 15.0, 0.18, 1.1)

    frame at ui_modal_pop:
        xsize 1560
        ysize 860
        padding (42, 34)
        background "images/ui/datapad_frame.png"

        vbox:
            xfill True
            yfill True
            spacing 20

            ## Header Bar
            hbox:
                xfill True
                yalign 0.5

                vbox:
                    spacing 3
                    hbox:
                        spacing 10
                        yalign 0.5
                        add Solid("#00E5C3", xsize=9, ysize=9) at ui_pulse_beacon yalign 0.5
                        text "HELIOS-VANGUARD // PERSONAL MEDIATION TERMINAL" size 14 color "#5E8DA8" kerning 2.6
                    text "STATION IX — DATAPAD OS v4.9" style "sci_header_text" size 30

                hbox:
                    xalign 1.0
                    yalign 0.5
                    spacing 12

                    $ _unread = unread_count()
                    textbutton ("LOGS & COMMS ({})".format(_unread) if _unread > 0 else "LOGS & COMMS") at ui_pill_hover:
                        style "sci_tab_button"
                        action SetVariable("datapad_tab", "logs")
                        selected (datapad_tab == "logs")

                    textbutton "CREW DOSSIERS" at ui_pill_hover:
                        style "sci_tab_button"
                        action SetVariable("datapad_tab", "dossiers")
                        selected (datapad_tab == "dossiers")

                    textbutton "STATION DECKS" at ui_pill_hover:
                        style "sci_tab_button"
                        action SetVariable("datapad_tab", "decks")
                        selected (datapad_tab == "decks")

                    textbutton "CLOSE [[ESC]" at ui_pill_hover:
                        style "sci_close_button"
                        action Hide("datapad")

            add Solid("#00E5C345", xfill=True, ysize=2)

            ## ================================================================
            ## TAB 1: LOGS & ENCRYPTED COMMS
            ## ================================================================
            if datapad_tab == "logs":
                hbox at ui_panel_enter:
                    xfill True
                    yfill True
                    spacing 26

                    ## Left list of unlocked logs
                    viewport:
                        xsize 470
                        yfill True
                        scrollbars "vertical"
                        mousewheel True
                        draggable True

                        vbox:
                            spacing 10
                            for log_id in reversed(unlocked_logs):
                                $ _entry = LOGS_DB.get(log_id)
                                if _entry:
                                    $ _is_unread = log_id in unread_logs
                                    button at ui_nav_btn:
                                        style "sci_list_button"
                                        selected (selected_log_id == log_id)
                                        action [
                                            SetVariable("selected_log_id", log_id),
                                            Function(mark_log_read, log_id),
                                        ]

                                        vbox:
                                            spacing 4
                                            hbox:
                                                xfill True
                                                text _entry["code"] size 14 bold True color ("#00E5C3" if _is_unread else "#6E92AC") kerning 1.6
                                                if _is_unread:
                                                    text "NEW" xalign 1.0 size 13 bold True color "#FFB020" kerning 1.8
                                            text _entry["title"] size 19 bold True color "#EEF8FF"
                                            text _entry["classification"] size 13 color "#80A6C0" kerning 1.2

                    ## Right reading pane
                    frame:
                        xfill True
                        yfill True
                        background Frame("images/ui/card_glass.png", 26, 26)
                        padding (36, 30)

                        $ _cur = LOGS_DB.get(selected_log_id)
                        if _cur:
                            viewport:
                                scrollbars "vertical"
                                mousewheel True
                                draggable True
                                vbox:
                                    spacing 14
                                    hbox:
                                        xfill True
                                        $ _meta_hdr = _cur["code"] + " // " + _cur["classification"]
                                        $ _sender_str = "FROM: " + _cur["sender"]
                                        text _meta_hdr size 16 bold True color "#00E5C3" kerning 2.2
                                        text _cur["timestamp"] xalign 1.0 size 15 color "#7EA2BA"

                                    text _cur["title"] size 30 bold True color "#F4FAFF"
                                    text _sender_str size 16 color "#8AB0C8"
                                    add Solid("#00E5C338", xfill=True, ysize=1)
                                    null height 4
                                    text _cur["body"] style "sci_body_text" size 22 substitute False

            ## ================================================================
            ## TAB 2: CREW DOSSIERS & AFFINITY STANDING
            ## ================================================================
            elif datapad_tab == "dossiers":
                hbox at ui_panel_enter:
                    xfill True
                    yfill True
                    spacing 26

                    ## Left character selector
                    vbox:
                        xsize 410
                        spacing 10
                        for cid in ["elena", "kira", "tomas", "hale", "priya"]:
                            $ _d = DOSSIERS_DB[cid]
                            button at ui_nav_btn:
                                style "sci_list_button"
                                selected (selected_dossier_id == cid)
                                action SetVariable("selected_dossier_id", cid)
                                hbox:
                                    spacing 14
                                    yalign 0.5
                                    add Solid(_d["accent"], xsize=5, ysize=42)
                                    vbox:
                                        spacing 2
                                        text _d["name"] size 20 bold True color "#F0F8FF"
                                        text _d["role"] size 13 color "#7FA4BC"

                    ## Right dossier panel
                    frame:
                        xfill True
                        yfill True
                        background Frame("images/ui/card_glass.png", 26, 26)
                        padding (38, 32)

                        $ _sel = DOSSIERS_DB[selected_dossier_id]
                        $ _score = (
                            elena_affinity if selected_dossier_id == "elena" else
                            kira_affinity if selected_dossier_id == "kira" else
                            tomas_trust if selected_dossier_id == "tomas" else
                            priya_trust if selected_dossier_id == "priya" else
                            hale_suspicion
                        )
                        $ _tier = relationship_tier(_score, selected_dossier_id)
                        $ _metric_label = "SUSPICION LEVEL" if selected_dossier_id == "hale" else "TRUST & STANDING"

                        vbox:
                            spacing 18
                            hbox:
                                spacing 24
                                yalign 0.5
                                if selected_dossier_id == "elena":
                                    add "images/ui/portrait_elena.png" xsize 148 ysize 148
                                elif selected_dossier_id == "kira":
                                    add "images/ui/portrait_kira.png" xsize 148 ysize 148
                                elif selected_dossier_id == "tomas":
                                    add "images/ui/portrait_tomas.png" xsize 148 ysize 148
                                elif selected_dossier_id == "priya":
                                    add "images/ui/portrait_priya.png" xsize 148 ysize 148
                                else:
                                    add "images/ui/portrait_hale.png" xsize 148 ysize 148
                                vbox:
                                    spacing 6
                                    yalign 0.5
                                    text _sel["name"] size 34 bold True color "#F4FAFF"
                                    text _sel["role"] size 18 color _sel["accent"] kerning 1.6

                            add Solid("#00E5C335", xfill=True, ysize=1)

                            hbox:
                                spacing 34
                                vbox:
                                    spacing 6
                                    text _metric_label size 14 bold True color "#7AA0B8" kerning 2.2
                                    text _tier size 24 bold True color _sel["accent"] kerning 1.6
                                vbox:
                                    spacing 8
                                    yalign 0.5
                                    bar:
                                        value StaticValue(max(0, min(6, _score)), 6)
                                        xsize 340
                                        ysize 24
                                        left_bar Frame("gui/bar/left.png", 6, 6)
                                        right_bar Frame("gui/bar/right.png", 6, 6)

                            text "PSYCHOLOGICAL & SERVICE PROFILE" size 15 bold True color "#7AA0B8" kerning 2.2
                            text _sel["bio"] style "sci_body_text"

                            null height 6
                            text "FIELD OBSERVATIONS" size 15 bold True color "#00E5C3" kerning 2.2
                            if selected_dossier_id == "elena":
                                if flag_ep2_kiss_elena:
                                    text "• Shared a deeply intimate sanctuary moment in Medbay before the Sub-Deck 0 breach." style "sci_body_text" size 20 color "#A8EDE2"
                                elif flag_elena_confided:
                                    text "• Confided in you about the Nereid-B survey team's synchronized neural anomalies." style "sci_body_text" size 20 color "#A8EDE2"
                                else:
                                    text "• Running double shifts in Medbay. Hiding deeper exhaustion behind steady composure." style "sci_body_text" size 20
                            elif selected_dossier_id == "kira":
                                if flag_ep2_kiss_kira:
                                    text "• Dropped her corporate armor completely in the Deck 2 alcove; fighting shoulder-to-shoulder with you." style "sci_body_text" size 20 color "#FFC2B8"
                                elif flag_kira_respected:
                                    text "• Recognized your calm authority during the corridor standoff; questioning Hale's containment orders." style "sci_body_text" size 20 color "#FFC2B8"
                                else:
                                    text "• Treating you as an unvetted outsider under Helios Security Directive 09-BLACK." style "sci_body_text" size 20
                            elif selected_dossier_id == "tomas":
                                if flag_scrubber_evidence:
                                    text "• Helped recover the intentional thermal bypass shim from Scrubber Stack 3B." style "sci_body_text" size 20 color "#B8DEFA"
                                else:
                                    text "• Working non-stop on Deck 3 to stabilize station oxygen output." style "sci_body_text" size 20
                            elif selected_dossier_id == "priya":
                                if flag_priya_rescued:
                                    text "• Extracted alive from Sub-Deck 0 Cargo Vault C; holds direct xeno-geological data on Specimen Zero." style "sci_body_text" size 20 color "#F8DC9E"
                                else:
                                    text "• Officially listed on Nereid-B rotation; bloodied data chip suggests Hale sealed her in Sub-Deck 0." style "sci_body_text" size 20 color "#F2D79B"
                            else:
                                if flag_ep2_hale_confronted:
                                    text "• Unmasked at gunpoint in Sub-Deck 0; triggered the 45 MW overload before being incapacitated." style "sci_body_text" size 20 color "#F2D79B"
                                else:
                                    text "• Sealed Executive Deck & Sub-Deck 0 immediately after communications failed." style "sci_body_text" size 20 color "#F2D79B"

            ## ================================================================
            ## TAB 3: STATION DECK TELEMETRY
            ## ================================================================
            else:
                vbox at ui_panel_enter:
                    spacing 14
                    xfill True
                    text "ORBITAL RELAY STATION IX — LIVE STRUCTURAL & LIFE-SUPPORT MAP" size 16 bold True color "#00E5C3" kerning 2.2

                    grid 2 4:
                        xfill True
                        spacing 12
                        for dkey, dlabel in DECK_LABELS:
                            $ _st = deck_status.get(dkey, "NOMINAL")
                            $ _col = (
                                "#FF3B5C" if _st in ("CRITICAL", "SABOTAGED", "LOCKDOWN", "ALERT") else
                                "#FFB020" if _st in ("RESTRICTED", "STRAINED", "DEGRADED") else
                                "#00E5C3"
                            )
                            frame:
                                background Frame("images/ui/card_glass.png", 20, 20)
                                padding (24, 15)
                                xfill True
                                hbox:
                                    xfill True
                                    yalign 0.5
                                    hbox:
                                        spacing 12
                                        yalign 0.5
                                        add Solid(_col, xsize=9, ysize=9) at ui_pulse_beacon yalign 0.5
                                        vbox:
                                            spacing 2
                                            text dlabel size 18 bold True color "#EEF8FF"
                                            text "ATMOSPHERE SEAL: ACTIVE" size 12 color "#6E92AC" kerning 1.4
                                    frame:
                                        xalign 1.0
                                        yalign 0.5
                                        background Solid("#0B1E2E")
                                        padding (14, 6)
                                        text _st size 14 bold True color _col kerning 2.0

                    null height 8
                    frame:
                        background Frame("images/ui/card_glass.png", 22, 22)
                        padding (26, 16)
                        xfill True
                        hbox:
                            spacing 42
                            text "O2 RESERVES: [station_o2]%" size 21 bold True color o2_status_color() kerning 1.4
                            text "CREW MORALE: [crew_morale]%" size 21 bold True color morale_status_color() kerning 1.4
                            text get_blackout_str() size 21 bold True color ("#FF5B73" if blackout_active else "#00E5C3") kerning 1.4
