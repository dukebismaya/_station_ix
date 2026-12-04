## ============================================================================
## STATION IX — Main Menu Dynamic Space Backdrops (Bridge & Deep-Space Void)
## Switchable between authentic comic-3D Observation Bridge and GLSL Dark Void
## ============================================================================

default persistent.menu_bg_mode = "bridge"
default persistent.enable_menu_fx = True

init python:
    import math

    def toggle_menu_bg_mode():
        if getattr(persistent, "menu_bg_mode", "bridge") == "bridge":
            persistent.menu_bg_mode = "deep_space"
        else:
            persistent.menu_bg_mode = "bridge"
        if renpy.loadable("audio/sfx/ui_click.wav"):
            renpy.sound.play("audio/sfx/ui_click.wav")
        renpy.transition(Dissolve(0.35), layer="screens")
        renpy.restart_interaction()

    class StarfieldDisplayable(renpy.Displayable):
        """Lightweight 60fps ethereal drifting cosmic starlight & glittering motes.
        Top-level class with pure primitive fields (100% picklable)."""
        def __init__(self, width=1920, height=1080, count=95, full_height=False, **kwargs):
            super(StarfieldDisplayable, self).__init__(**kwargs)
            self.width = int(width)
            self.height = int(height)
            self.count = int(count)
            self.full_height = bool(full_height)
            self.stars = []
            seed = 90421
            h_cap = self.height if self.full_height else int(self.height * 0.74)
            for i in range(self.count):
                seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                x = float(seed % self.width)
                seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                y = float(seed % h_cap)
                seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                depth = 0.25 + (float(seed % 100) / 100.0) * 1.25
                seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
                tint_idx = seed % 3
                self.stars.append((x, y, depth, tint_idx))

        def render(self, width, height, st, at):
            w = self.width
            h = self.height
            r = renpy.Render(w, h)
            canvas = r.canvas()

            mx, my = renpy.get_mouse_pos()
            px_off = ((mx / max(1.0, float(config.screen_width))) - 0.5) * 32.0
            py_off = ((my / max(1.0, float(config.screen_height))) - 0.5) * 18.0
            max_y = float(h if self.full_height else int(h * 0.76))

            for bx, by, depth, tint_idx in self.stars:
                speed = (24.0 if self.full_height else 18.0) * depth * depth
                sx = (bx - st * speed - px_off * depth) % w
                sy = (by - st * (speed * 0.08) - py_off * depth) % max_y

                tw = 0.50 + 0.50 * math.sin(st * (1.8 + depth * 1.4) + bx * 0.03)
                if tw < 0.30:
                    continue

                if tint_idx == 0:
                    col = "#E2F2FFBB" if depth > 0.85 else "#88B4D855"
                elif tint_idx == 1:
                    col = "#78FFEECC" if depth > 0.90 else "#4CE8D050"
                else:
                    col = "#FFD89EBB" if depth > 0.90 else "#E8B85848"

                if depth > 1.10 and tw > 0.82:
                    # Occasional crisp 4-point glittering star sparkle
                    canvas.line(col, (sx - 6.0, sy), (sx + 6.0, sy), width=1)
                    canvas.line(col, (sx, sy - 6.0), (sx, sy + 6.0), width=1)
                    canvas.rect("#FFFFFFDD", (int(sx), int(sy), 2, 2))
                elif depth > 0.95:
                    streak_len = 8.0 + depth * 8.0
                    canvas.line(col, (sx, sy), (sx + streak_len, sy + streak_len * 0.08), width=1)
                elif depth > 0.60:
                    canvas.rect(col, (int(sx), int(sy), 2, 2))
                else:
                    canvas.rect(col, (int(sx), int(sy), 1, 1))

            renpy.redraw(self, 0.042)
            return r


transform ctc_speaker_tint(col):
    matrixcolor TintMatrix(col)

## Ethereal darkened atmospheric grade & gentle weightless bridge glide
transform menu_bridge_glide:
    subpixel True
    xalign 0.5
    yalign 0.5
    zoom 1.08
    matrixcolor BrightnessMatrix(-0.08) * ContrastMatrix(1.08) * SaturationMatrix(1.06)
    parallel:
        block:
            ease 16.0 xoffset -24 yoffset -10 zoom 1.11
            ease 16.0 xoffset 20 yoffset 8 zoom 1.08
            repeat
    parallel:
        function make_parallax_3d(-18.0, -9.0)


screen interstellar_space_backdrop(dimmed=False):

    $ _fx_on = bool(getattr(persistent, "enable_menu_fx", True))

    if getattr(persistent, "menu_bg_mode", "bridge") == "deep_space":
        ## ALTERNATIVE MODE: Real-time GLSL Dark Cosmic Void + Glittering Stars + Eclipse Planet
        if _fx_on and persistent.enable_3d_fx:
            add Solid("#03060C", xsize=1920, ysize=1080) at vfx_deep_space_void
        else:
            add Solid("#03060C", xsize=1920, ysize=1080)

        if _fx_on:
            add StarfieldDisplayable(width=1920, height=1080, count=120, full_height=True)

            ## Dark rim-lit Eclipse Planet & crescent Moon drifting slowly in deep space
            fixed at parallax_bg:
                add "images/ui/space/eclipse_planet.png" at ui_planet_float(18, 12, 26.0) pos (1390, 500) zoom 1.02

            fixed at parallax_char:
                add "images/ui/space/eclipse_moon.png" at ui_planet_float(22, 14, 18.0) pos (1695, 220) zoom 0.90

            fixed at parallax_fg:
                add "images/ui/holo_ring_outer.png" at ui_ring_spin_cw(78.0, 0.28) pos (1390, 500)
                add "images/ui/holo_ring_inner.png" at ui_ring_spin_ccw(52.0, 0.22) pos (1390, 500)
                add "images/ui/bokeh_glow.png" at ui_bokeh_drift(0.60, 0.58, 16.0, 0.30, 1.40)
                add "images/ui/bokeh_glow.png" at ui_bokeh_drift(0.84, 0.28, 20.0, 0.24, 1.10)
        else:
            ## Low-GPU static dark eclipse framing when Main Menu Live FX is disabled
            add "images/ui/space/eclipse_planet.png" anchor (0.5, 0.5) pos (1390, 500) zoom 1.02
            add "images/ui/space/eclipse_moon.png" anchor (0.5, 0.5) pos (1695, 220) zoom 0.90

    else:
        ## DEFAULT MODE: Authentic Comic-3D Observation Bridge Vista with Ethereal Motion
        if _fx_on:
            add Transform("images/bg/bg_observation_deck.png", xsize=1920, ysize=1080, fit="cover") at menu_bridge_glide, vfx_cinematic_grade(0.36, 0.24, 0.014)
        else:
            add Transform("images/bg/bg_observation_deck.png", xsize=1920, ysize=1080, fit="cover")

        ## Soft deep-space indigo atmospheric veil for moody ethereal darkness
        add Solid("#040B1A44")

        if _fx_on:
            ## Live drifting ethereal starlight & micro-motes gliding across the curved viewport
            add StarfieldDisplayable(width=1920, height=1080, count=95, full_height=False)

            ## Subtle holographic canopy telemetry rings & volumetric bokeh projected over viewport
            fixed at parallax_fg:
                add "images/ui/holo_ring_outer.png" at ui_ring_spin_cw(74.0, 0.30) pos (1260, 440)
                add "images/ui/holo_ring_inner.png" at ui_ring_spin_ccw(50.0, 0.24) pos (1260, 440)
                add "images/ui/bokeh_glow.png" at ui_bokeh_drift(0.56, 0.48, 16.0, 0.34, 1.50)
                add "images/ui/bokeh_glow.png" at ui_bokeh_drift(0.82, 0.30, 19.0, 0.28, 1.15)
                add "images/ui/bokeh_glow.png" at ui_bokeh_drift(0.68, 0.64, 14.0, 0.24, 1.25)
                add "images/ui/dust_cyan.png" at dust_float_slow(0.52, 0.74, 14.0)
                add "images/ui/dust_amber.png" at dust_float_slow(0.74, 0.56, 17.0)
                add "images/ui/dust_cyan.png" at dust_float_slow(0.86, 0.78, 12.5)
                add "images/ui/dust_amber.png" at dust_float_slow(0.62, 0.36, 18.5)

    if dimmed:
        add Solid("#040A1498")
