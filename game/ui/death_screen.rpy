## ============================================================================
## STATION IX — Dynamic Mission Terminated / Realistic Death Screen
## Features live GPU-canvas ECG flatline monitor + instant checkpoint retry!
## ============================================================================

init python:
    import math

    class FlatlineECGDisplayable(renpy.Displayable):
        """Animated medical telemetry ECG trace: faint dying pulse -> cold flatline sweep."""
        def __init__(self, width=780, height=110, **kwargs):
            super(FlatlineECGDisplayable, self).__init__(**kwargs)
            self.w = int(width)
            self.h = int(height)

        def render(self, width, height, st, at):
            r = renpy.Render(self.w, self.h)
            c = r.canvas()
            mid = self.h // 2

            # Subtle dark grid lines
            for gx in range(0, self.w, 40):
                c.line((120, 22, 38, 46), (gx, 0), (gx, self.h), 1)
            for gy in (mid - 30, mid, mid + 30):
                c.line((120, 22, 38, 52), (0, gy), (self.w, gy), 1)

            # Scrolling red flatline trace with one dying blip on the far left
            head_x = int((st * 210.0) % self.w)
            pts = []
            step = 8
            for x in range(0, self.w, step):
                y = float(mid)
                if 36 <= x <= 92 and st < 2.2:
                    p = (x - 36.0) / 56.0
                    y -= math.sin(p * math.pi * 3.0) * math.exp(-((p - 0.5) * 4.0) ** 2) * 34.0 * max(0.0, 1.0 - st * 0.45)
                else:
                    y += math.sin(x * 0.12 + st * 4.0) * 0.8
                pts.append((x, int(y)))

            for i in range(len(pts) - 1):
                x0, y0 = pts[i]
                x1, y1 = pts[i + 1]
                # Brightness trail behind scan head
                dist = (head_x - x0) % self.w
                if dist < 24:
                    col = (255, 190, 200, 255)
                    w = 3
                elif dist < 240:
                    fade = 1.0 - (dist / 240.0)
                    col = (255, 59, 92, int(90 + 165 * fade))
                    w = 2
                else:
                    col = (180, 32, 54, 65)
                    w = 1
                c.line(col, (x0, y0), (x1, y1), w)

            # Bright scan head dot
            c.circle((255, 220, 228, 255), (head_x, mid), 4)
            c.circle((255, 59, 92, 130), (head_x, mid), 10, 2)

            renpy.redraw(self, 0.035)
            return r

transform death_card_enter:
    subpixel True
    xalign 0.5
    yalign 0.5
    alpha 0.0
    zoom 1.04
    parallel:
        easeout_cubic 0.45 alpha 1.0
    parallel:
        easeout_cubic 0.52 zoom 1.0

screen mission_failed(cause_code="VITAL SIGNS TERMINATED", headline="STATION IX LOST", detail="Life support flatlined before containment could be restored.", allow_assist_retry=True):
    modal True
    zorder 240

    add Solid("#090205E6")
    add "images/ui/alert_vignette.png" at alert_vignette_pulse

    frame at death_card_enter:
        xsize 960
        padding (52, 42)
        background Frame("images/ui/card_glass.png", 26, 26)

        vbox:
            xfill True
            spacing 18

            hbox:
                xalign 0.5
                spacing 12
                yalign 0.5
                add Solid("#FF3B5C", xsize=10, ysize=10) at ui_alert_beacon yalign 0.5
                text cause_code:
                    substitute False
                    font "fonts/RobotoCondensed-SemiBold.ttf"
                    size 16
                    bold True
                    color "#FF687F"
                    kerning 3.6
                add Solid("#FF3B5C", xsize=10, ysize=10) at ui_alert_beacon yalign 0.5

            text headline:
                substitute False
                xalign 0.5
                font "fonts/Exo2-ExtraBold.ttf"
                size 50
                color "#FFF0F2"
                kerning 6.0
                outlines [(2, "#24030A", 0, 2)]

            add Solid("#FF3B5C88", xfill=True, ysize=2)

            ## Live ECG Flatline Telemetry Monitor
            frame:
                xalign 0.5
                background Solid("#080308EB")
                padding (14, 10)
                add FlatlineECGDisplayable(780, 104)

            text detail:
                substitute False
                xalign 0.5
                textalign 0.5
                xmaximum 800
                font "fonts/Exo2-SemiBold.ttf"
                size 22
                color "#E6C6CC"
                line_spacing 7

            null height 8

            vbox:
                xalign 0.5
                spacing 14

                hbox:
                    xalign 0.5
                    spacing 16

                    textbutton "RETRY CHECKPOINT" at ui_pill_hover:
                        style "mg_primary_button"
                        action Return("retry")

                    if allow_assist_retry:
                        textbutton "RETRY (+5s WINDOW)" at ui_pill_hover:
                            style "sci_tab_button"
                            action Return("retry_assist")

                    textbutton "LOAD ARCHIVE" at ui_pill_hover:
                        style "sci_tab_button"
                        action ShowMenu("load")

                textbutton "RETURN TO MAIN MENU" at ui_pill_hover:
                    xalign 0.5
                    style "sci_close_button"
                    action MainMenu(confirm=False)
