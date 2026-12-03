## ============================================================================
## STATION IX — Cinematic Camera Engine & Live Atmospheric VFX Overlays
## Designed for 100% Full-Frame Cinematic Shot Direction (1920x1080)
## ============================================================================

## Slow dramatic push-in (ideal for reveals, confessions, and tense standoffs)
transform cam_push_in(dur=14.0, end_zoom=1.07):
    subpixel True
    xalign 0.5
    yalign 0.5
    zoom 1.0
    easeout_sine dur zoom end_zoom

## Slow cinematic pull-back (establishing shots & vistas)
transform cam_pull_out(dur=14.0, start_zoom=1.08):
    subpixel True
    xalign 0.5
    yalign 0.5
    zoom start_zoom
    easeout_sine dur zoom 1.0

## Smooth horizontal tracking pan (left -> right)
transform cam_pan_right(dur=16.0):
    subpixel True
    yalign 0.5
    zoom 1.06
    xalign 0.25
    ease_quad dur xalign 0.75

## Smooth horizontal tracking pan (right -> left)
transform cam_pan_left(dur=16.0):
    subpixel True
    yalign 0.5
    zoom 1.06
    xalign 0.75
    ease_quad dur xalign 0.25

## Intimate gentle breathing zoom for close-up romance & quiet dialogue shots
transform cam_intimate:
    subpixel True
    xalign 0.5
    yalign 0.48
    zoom 1.02
    block:
        easein_sine 6.5 zoom 1.045 yoffset -6
        easeout_sine 6.5 zoom 1.02 yoffset 0
        repeat

## Subtle handheld tension sway for red-alert action & corridor standoffs
transform cam_handheld_alert:
    subpixel True
    xalign 0.5
    yalign 0.5
    zoom 1.04
    block:
        ease 1.6 xoffset -7 yoffset 4
        ease 1.9 xoffset 6 yoffset -5
        ease 1.5 xoffset -4 yoffset -3
        ease 1.8 xoffset 5 yoffset 5
        repeat

## Instant dramatic punch-in (e.g., shock realization or sudden confrontation)
transform cam_snap_in:
    subpixel True
    xalign 0.5
    yalign 0.48
    zoom 1.0
    easeout_cubic 0.35 zoom 1.08

## Subtle animated widescreen letterbox bars for marquee action/romance CGs
transform letterbox_top_in:
    ypos -64
    easeout_cubic 0.45 ypos 0

transform letterbox_bot_in:
    yalign 1.0
    yoffset 64
    easeout_cubic 0.45 yoffset 0

screen cinematic_letterbox():
    zorder 40
    add Solid("#03060C", xsize=1920, ysize=56) at letterbox_top_in
    add Solid("#03060C", xsize=1920, ysize=56) at letterbox_bot_in

## Subtle live orbital light-dust overlay for Observation Deck & Medbay scenes
screen vfx_orbital_dust():
    zorder 15
    add "images/ui/dust_cyan.png" at dust_float_slow(0.22, 0.68, 14.0)
    add "images/ui/dust_amber.png" at dust_float_slow(0.74, 0.52, 16.5)
    add "images/ui/dust_cyan.png" at dust_float_slow(0.58, 0.80, 12.0)
    add "images/ui/dust_amber.png" at dust_float_slow(0.35, 0.38, 18.0)

## Crisp cinematic scene transitions
define cut_flash = Fade(0.05, 0.03, 0.22, color="#E8FAFF")
define cut_crimson = Fade(0.06, 0.04, 0.28, color="#A81028")
define shot_dissolve = Dissolve(0.32)
define beat_dissolve = Dissolve(0.18)
