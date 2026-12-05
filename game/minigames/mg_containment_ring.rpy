## ============================================================================
## STATION IX — MINI-GAME 6 (Episode 2 Climax): Containment Ring Dampener
## Lock 4 harmonic counter-pulses inside the cyan resonance zone to save Vault C.
## ============================================================================

init python:
    import math

    class ContainmentRingState(object):
        """Top-level picklable real-time harmonic timing mini-game state."""
        def __init__(self):
            self.phase = 0.0
            self.speed = 2.45
            self.locks = 0
            self.required = 4
            self.feedback = "PRESS [SPACE] OR CLICK BELOW WHEN THE BAR ENTERS THE BLUE ZONE"
            self.feedback_col = "#8BB4CC"
            self.solved = False

        def needle_pos(self):
            # Oscillates smoothly between 0.0 and 1.0
            return 0.5 + 0.46 * math.sin(self.phase)

        def tick(self, dt):
            if self.solved:
                return
            self.phase += dt * (self.speed + self.locks * 0.35)

        def pulse_dampen(self):
            if self.solved:
                return
            pos = self.needle_pos()
            # Generous center lock zone: 0.38 .. 0.62
            if 0.37 <= pos <= 0.63:
                self.locks += 1
                if self.locks >= self.required:
                    self.solved = True
                    self.feedback = "CONTAINMENT FIELD STABILIZED // SPECIMEN ZERO RESONANCE SUPPRESSED"
                    self.feedback_col = "#78FFEE"
                    if renpy.loadable("audio/sfx/signal_lock.wav"):
                        renpy.sound.play("audio/sfx/signal_lock.wav")
                else:
                    self.feedback = "HARMONIC NODE {} / {} DAMPENED — HOLD STEADY!".format(self.locks, self.required)
                    self.feedback_col = "#00E5C3"
                    if renpy.loadable("audio/sfx/scan_beep.wav"):
                        renpy.sound.play("audio/sfx/scan_beep.wav")
            else:
                self.feedback = "PHASE MISS! WAIT FOR THE NEEDLE TO CROSS THE CENTER CYAN BAND!"
                self.feedback_col = "#FF5B73"
                if renpy.loadable("audio/sfx/valve_alarm.wav"):
                    renpy.sound.play("audio/sfx/valve_alarm.wav")


screen mg_containment_ring():
    modal True
    zorder 135

    default ring = ContainmentRingState()

    if not ring.solved:
        timer 0.03 repeat True action Function(ring.tick, 0.03)
        key "K_SPACE" action Function(ring.pulse_dampen)
    else:
        key "K_RETURN" action Return("solved")
        key "K_SPACE" action Return("solved")

    add "gui/overlay/confirm.png"
    add "images/ui/scanlines.png"

    frame at ui_modal_pop:
        xsize 1560
        ysize 740
        padding (48, 36)
        background Frame("images/ui/minigame_frame_clean.png", 44, 44)

        vbox:
            xfill True
            yfill True
            spacing 24

            ## Header
            hbox:
                xfill True
                yalign 0.5
                vbox:
                    spacing 4
                    hbox:
                        spacing 10
                        yalign 0.5
                        add Solid("#00E5C3" if ring.solved else "#FF3B5C", xsize=10, ysize=10) at ui_alert_beacon yalign 0.5
                        text "SUB-DECK 0 // CARGO VAULT C — CONTAINMENT RING OVERLOAD" size 14 bold True color ("#00E5C3" if ring.solved else "#FF7B6B") kerning 2.6
                    text "HARMONIC FREQUENCY DAMPENER" style "sci_header_text" size 30

                textbutton "AUTO-DAMPEN // BYPASS" at ui_pill_hover:
                    xalign 1.0
                    yalign 0.5
                    style "sci_tab_button"
                    action Return("bypass")

            ## Node Lock Progress Indicator
            hbox:
                xalign 0.5
                spacing 24
                for i in range(4):
                    $ _lit = i < ring.locks
                    frame:
                        xsize 220
                        ysize 54
                        background Solid("#0A323CE8" if _lit else "#0A1622E8")
                        padding (16, 10)
                        hbox:
                            xalign 0.5
                            yalign 0.5
                            spacing 10
                            add Solid("#78FFEE" if _lit else "#284458", xsize=10, ysize=10) yalign 0.5
                            text ("RING NODE 0{}".format(i + 1)) size 15 bold True color ("#78FFEE" if _lit else "#6A8CA4") kerning 1.8

            ## Sweeping Harmonic Lock Bar
            frame:
                background Frame("images/ui/card_glass.png", 22, 22)
                padding (36, 34)
                xfill True

                vbox:
                    spacing 18

                    fixed:
                        xsize 1320
                        ysize 110
                        xalign 0.5

                        ## Full resonance track
                        add Solid("#06101B", xsize=1320, ysize=72) ypos 19
                        ## Sweet-spot cyan lock zone (37% .. 63% of 1320 -> x=488, w=344)
                        add Solid("#00E5C335", xsize=344, ysize=72) xpos 488 ypos 19
                        add Solid("#78FFEE", xsize=3, ysize=86) xpos 488 ypos 12
                        add Solid("#78FFEE", xsize=3, ysize=86) xpos 832 ypos 12
                        add Solid("#78FFEE88", xsize=2, ysize=96) xpos 660 ypos 7

                        ## Live sweeping pulse needle
                        $ _nx = int(ring.needle_pos() * 1300)
                        add Solid("#FFFFFF" if ring.solved else "#FF4D6A", xsize=14, ysize=104) xpos _nx ypos 3

                    text ring.feedback xalign 0.5 size 17 bold True color ring.feedback_col kerning 1.4 substitute False

            ## Primary Trigger / Continue Button
            hbox:
                xalign 0.5
                if ring.solved:
                    textbutton "SEIZE CONTAINMENT & EXTRACT PRIYA" at ui_pill_hover:
                        style "mg_primary_button"
                        xsize 540
                        ysize 58
                        action Return("solved")
                else:
                    textbutton "FIRE COUNTER-PULSE [[SPACE]" at ui_pill_hover:
                        style "mg_primary_button"
                        xsize 460
                        ysize 58
                        action Function(ring.pulse_dampen)
