## ============================================================================
## STATION IX — MINI-GAME 3: Medbay Neural Anomaly Scanner
## Sweep bandpass filter to ~7.4 Hz and isolate the 3 Specimen Zero spike nodes.
## ============================================================================

init python:
    import math

    TARGET_HZ = 7.42
    NODE_POSITIONS = [0.24, 0.54, 0.81]

    class NeuralTraceDisplayable(renpy.Displayable):
        def __init__(self, bandpass_hz=3.2, isolated=None, width=1380, height=350, **kwargs):
            super(NeuralTraceDisplayable, self).__init__(**kwargs)
            self.bandpass_hz = float(bandpass_hz)
            self.isolated = list(isolated or [])
            self.width = int(width)
            self.height = int(height)

        def render(self, width, height, st, at):
            w = self.width
            h = self.height
            r = renpy.Render(w, h)
            canvas = r.canvas()

            canvas.rect("#050D17F2", (0, 0, w, h))

            # Subtle vertical grid
            for gx in range(0, w, 92):
                canvas.line("#0D2638", (gx, 0), (gx, h), width=1)

            # Calculate filter clarity around 7.42 Hz
            hz_dist = abs(self.bandpass_hz - TARGET_HZ)
            clarity = max(0.0, min(1.0, 1.0 - (hz_dist / 1.8)))

            # Highlight synchronized anomaly columns when filter is near 7.42 Hz
            for idx, npos in enumerate(NODE_POSITIONS):
                nx = int(npos * w)
                is_locked = idx in self.isolated
                if is_locked:
                    canvas.rect("#00E5C322", (nx - 36, 0, 72, h))
                    canvas.line("#78FFEE", (nx, 0), (nx, h), width=2)
                elif clarity > 0.35:
                    col = "#FFB02044" if clarity > 0.65 else "#4CE8D020"
                    canvas.rect(col, (nx - 24, 0, 48, h))

            # Render 4 Nereid-B patient neural traces
            row_h = h / 4.0
            steps = 150
            for ch in range(4):
                base_y = row_h * (ch + 0.5)
                canvas.line("#103044", (0, int(base_y)), (w, int(base_y)), width=1)
                pts = []
                for i in range(steps + 1):
                    u = float(i) / float(steps)
                    x = u * w
                    # Base organic noise
                    sig = (
                        math.sin(u * 28.0 + st * 3.2 + ch * 1.4) * 5.0
                        + math.cos(u * 61.0 - st * 4.5 + ch * 0.9) * 3.0
                    )
                    # Add synchronized anomaly spikes boosted by bandpass filter clarity
                    for idx, npos in enumerate(NODE_POSITIONS):
                        d = (u - npos) / 0.018
                        pulse = math.exp(-d * d)
                        if pulse > 0.02:
                            spike = math.sin((u - npos) * 180.0 + st * 9.0)
                            amp = (7.0 + 26.0 * clarity) * (1.2 if idx in self.isolated else 1.0)
                            sig += pulse * spike * amp
                    pts.append((x, base_y - sig))

                line_col = "#4CE8D0" if clarity > 0.6 else "#5D8CA8"
                canvas.lines(line_col, False, pts, width=2)

            renpy.redraw(self, 0.03)
            return r


screen mg_neural_scan():
    modal True
    zorder 135

    default bandpass_hz = 3.2
    default isolated_nodes = []
    default anomaly_played = False

    $ _in_band = (6.8 <= bandpass_hz <= 8.0)
    $ _all_done = (len(isolated_nodes) >= 3)

    timer 0.14 repeat True action If(
        _all_done and not anomaly_played,
        [SetScreenVariable("anomaly_played", True), Play("sound", "audio/sfx/scan_anomaly.wav")]
    )

    add "gui/overlay/confirm.png"
    add "images/ui/scanlines.png"

    frame at ui_modal_pop:
        xsize 1560
        ysize 880
        padding (44, 34)
        background "images/ui/minigame_frame.png"

        vbox:
            xfill True
            yfill True
            spacing 18

            ## Header
            hbox:
                xfill True
                yalign 0.5

                vbox:
                    spacing 4
                    hbox:
                        spacing 10
                        yalign 0.5
                        add Solid("#4CE8D0" if _all_done else "#FFB020", xsize=10, ysize=10) at ui_pulse_beacon yalign 0.5
                        text "MEDBAY BIO-INFIRMARY // NEREID-B TEAM REM TELEMETRY" size 14 bold True color "#4CE8D0" kerning 2.6
                    text "NEURAL ANOMALY SCANNER" style "sci_header_text" size 30

                hbox:
                    xalign 1.0
                    yalign 0.5
                    spacing 14
                    textbutton "AUTO-ISOLATE // BYPASS" at ui_pill_hover:
                        style "sci_tab_button"
                        action Return("bypass")

            null height 6

            ## Instructions + Patient Legend
            hbox:
                xfill True
                text "Sweep the Harmonic Bandpass Filter until synchronized spikes sharpen (~7.4 Hz), then click all 3 vertical spike nodes." size 19 color "#B4D4E8"
                text ("NODES ISOLATED: {} / 3".format(len(isolated_nodes))) xalign 1.0 size 18 bold True color ("#78FFEE" if _all_done else "#FFB020") kerning 1.6

            ## Multi-Channel Oscilloscope + Overlay Isolation Hotspots
            frame:
                background Frame("images/ui/card_glass.png", 20, 20)
                padding (16, 16)
                xfill True
                ysize 386

                fixed:
                    xsize 1440
                    ysize 350
                    xalign 0.5

                    add NeuralTraceDisplayable(bandpass_hz=bandpass_hz, isolated=isolated_nodes, width=1440, height=350)

                    ## Patient Channel Tags on Left Edge
                    vbox:
                        xpos 12
                        ypos 18
                        spacing 68
                        text "CH-01 // KOVACS" size 13 bold True color "#84B2CE" kerning 1.4
                        text "CH-02 // PATEL" size 13 bold True color "#84B2CE" kerning 1.4
                        text "CH-03 // LIN" size 13 bold True color "#84B2CE" kerning 1.4
                        text "CH-04 // OKAFOR" size 13 bold True color "#84B2CE" kerning 1.4

                    ## Clickable Spike Isolation Buttons positioned cleanly over the 3 columns
                    for idx, nx in [(0, 345), (1, 777), (2, 1166)]:
                        $ _locked = (idx in isolated_nodes)
                        $ _lbl = "LOCKED" if _locked else ("ISOLATE" if _in_band else "NOISE")
                        textbutton _lbl at ui_pill_hover:
                            pos (nx, 312)
                            anchor (0.5, 0.5)
                            style "sci_tab_button"
                            sensitive (_in_band and not _locked)
                            action [
                                SetScreenVariable("isolated_nodes", list(isolated_nodes) + [idx]),
                                Play("sound", "audio/sfx/scan_beep.wav"),
                            ]

            ## Harmonic Bandpass Tuner Card
            frame:
                background Frame("images/ui/card_glass.png", 22, 22)
                padding (30, 22)
                xfill True

                vbox:
                    spacing 14

                    hbox:
                        xfill True
                        text "HARMONIC BANDPASS FILTER" size 16 bold True color "#00E5C3" kerning 2.2
                        text ("{:.2f} Hz  {}".format(bandpass_hz, "// RESONANCE LOCK BAND" if _in_band else "// SCANNING SPECTRUM")) xalign 1.0 size 18 bold True color ("#78FFEE" if _in_band else "#90B4CA")

                    hbox:
                        xfill True
                        spacing 16
                        yalign 0.5
                        text "1.0 Hz" size 15 color "#7094AC" yalign 0.5
                        textbutton "-" at ui_pill_hover style "sci_tab_button" action [SetScreenVariable("bandpass_hz", round(max(1.0, bandpass_hz - 0.30), 2)), Play("sound", "audio/sfx/signal_tone.wav")]
                        bar style "slider" xsize 960 yalign 0.5 value ScreenVariableValue("bandpass_hz", 11.0, offset=1.0, step=0.1)
                        textbutton "+" at ui_pill_hover style "sci_tab_button" action [SetScreenVariable("bandpass_hz", round(min(12.0, bandpass_hz + 0.30), 2)), Play("sound", "audio/sfx/signal_tone.wav")]
                        text "12.0 Hz" size 15 color "#7094AC" yalign 0.5

                    if _all_done:
                        hbox:
                            xfill True
                            yalign 0.5
                            text "FORENSIC MATCH: 7.42 Hz STANDING-WAVE CARRIER ORIGINATING FROM SUB-DECK 0!" size 18 bold True color "#78FFEE" yalign 0.5
                            textbutton "LOG ANOMALY TO DATAPAD & CONTINUE" at ui_pill_hover:
                                xalign 1.0
                                style "mg_primary_button"
                                xsize 460
                                ysize 54
                                action Return("solved")
                    else:
                        text ("RESONANCE DETECTED NEAR 7.4 Hz — CLICK ALL 3 ISOLATE PINS ABOVE!" if _in_band else "SLIDE THE BANDPASS FILTER UNTIL THE SYNCHRONIZED SPIKES EMERGE FROM BACKGROUND NOISE") size 15 bold True color ("#FFB020" if _in_band else "#7A9EB6") kerning 1.4
