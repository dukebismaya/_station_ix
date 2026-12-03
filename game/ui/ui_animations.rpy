## ============================================================================
## STATION IX — Smooth ATL UI Animation Library
## ============================================================================

## Panel & Content Smooth Entrance
transform ui_panel_enter:
    subpixel True
    on show:
        alpha 0.0
        yoffset 12
        parallel:
            easeout_cubic 0.20 alpha 1.0
        parallel:
            easeout_cubic 0.22 yoffset 0

## Modal Pop-In (Confirm, Datapad, Input, Summary)
transform ui_modal_pop:
    subpixel True
    xalign 0.5
    yalign 0.5
    on show:
        alpha 0.0
        zoom 0.97
        parallel:
            easeout_cubic 0.18 alpha 1.0
        parallel:
            easeout_cubic 0.20 zoom 1.0

## Sidebar Smooth Slide-In
transform ui_sidebar_enter:
    subpixel True
    on show:
        alpha 0.0
        xoffset -16
        parallel:
            easeout_cubic 0.20 alpha 1.0
        parallel:
            easeout_cubic 0.22 xoffset 0

## Navigation Sidebar Button Hover Slide
transform ui_nav_btn:
    subpixel True
    on idle:
        easeout_quad 0.14 xoffset 0
    on hover:
        easeout_quad 0.14 xoffset 10
    on selected_idle:
        easeout_quad 0.14 xoffset 6
    on selected_hover:
        easeout_quad 0.14 xoffset 10

## Save/Load Slot Card Smooth Hover Lift & Glow
transform ui_slot_card:
    subpixel True
    on idle:
        easeout_quad 0.14 yoffset 0 matrixcolor BrightnessMatrix(0.0)
    on hover:
        easeout_quad 0.14 yoffset -6 matrixcolor BrightnessMatrix(0.05)
    on selected_idle:
        easeout_quad 0.14 yoffset -2 matrixcolor BrightnessMatrix(0.02)
    on selected_hover:
        easeout_quad 0.14 yoffset -6 matrixcolor BrightnessMatrix(0.06)

## Choice Card Staggered Entrance + Smooth Hover Glide
transform ui_choice_card(delay=0.0):
    subpixel True
    on show:
        alpha 0.0
        yoffset 12
        pause delay
        parallel:
            easeout_cubic 0.20 alpha 1.0
        parallel:
            easeout_cubic 0.22 yoffset 0
    on idle:
        easeout_quad 0.14 xoffset 0
    on hover:
        easeout_quad 0.14 xoffset 10

## Small Action / Pagination Pill Micro-Lift
transform ui_pill_hover:
    subpixel True
    on idle:
        easeout_quad 0.12 yoffset 0
    on hover:
        easeout_quad 0.12 yoffset -3
    on selected_idle:
        easeout_quad 0.12 yoffset -1
    on selected_hover:
        easeout_quad 0.12 yoffset -3

## HUD Top Telemetry Bar Entrance
transform ui_hud_slide:
    subpixel True
    on show:
        alpha 0.0
        yoffset -24
        parallel:
            easeout_cubic 0.30 alpha 1.0
        parallel:
            easeout_cubic 0.32 yoffset 0

## Dialogue Window Smooth Entrance
transform ui_say_enter:
    subpixel True
    on show:
        alpha 0.0
        yoffset 12
        parallel:
            easeout_cubic 0.20 alpha 1.0
        parallel:
            easeout_cubic 0.22 yoffset 0

## Breathing Neon Status LED Pulse
transform ui_pulse_beacon:
    alpha 1.0
    block:
        ease 1.0 alpha 0.35
        ease 1.0 alpha 1.0
        repeat

## Slow Continuous Holographic Scan-Bar Sweep Across Menus
transform ui_scan_sweep:
    subpixel True
    ypos -160
    alpha 0.75
    block:
        linear 7.5 ypos 1160
        ypos -160
        pause 1.2
        repeat
