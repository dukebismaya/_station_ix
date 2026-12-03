## ============================================================================
## STATION IX — Dynamic ATL Transforms, Breathing, Focus & Camera FX
## ============================================================================

## Subtle organic breathing transform applied to active character sprites
transform char_breathe:
    subpixel True
    yoffset 0
    yzoom 1.0
    block:
        easein 1.9 yoffset -3 yzoom 1.004
        easeout 2.1 yoffset 0 yzoom 1.0
        repeat

## Speaker emphasis & non-speaker dimming
transform focus_on:
    subpixel True
    ease 0.20 zoom 1.02 matrixcolor BrightnessMatrix(0.03) * SaturationMatrix(1.04)

transform focus_off:
    subpixel True
    ease 0.22 zoom 0.985 matrixcolor BrightnessMatrix(-0.18) * SaturationMatrix(0.84)

transform focus_neutral:
    subpixel True
    ease 0.20 zoom 1.0 matrixcolor BrightnessMatrix(0.0) * SaturationMatrix(1.0)

## Stage anchor positions (1920x1080 native)
transform stage_center:
    subpixel True
    xalign 0.5
    yalign 1.0
    yoffset 24
    alpha 0.0
    parallel:
        ease 0.35 alpha 1.0
    parallel:
        ease 0.35 yoffset 0
    parallel:
        block:
            easein 1.9 yoffset -3 yzoom 1.004
            easeout 2.1 yoffset 0 yzoom 1.0
            repeat

transform stage_left:
    subpixel True
    xalign 0.24
    yalign 1.0
    xoffset -40
    alpha 0.0
    parallel:
        ease 0.38 alpha 1.0
    parallel:
        ease 0.38 xoffset 0
    parallel:
        block:
            easein 2.0 yoffset -3 yzoom 1.004
            easeout 2.2 yoffset 0 yzoom 1.0
            repeat

transform stage_right:
    subpixel True
    xalign 0.76
    yalign 1.0
    xoffset 40
    alpha 0.0
    parallel:
        ease 0.38 alpha 1.0
    parallel:
        ease 0.38 xoffset 0
    parallel:
        block:
            easein 1.8 yoffset -3 yzoom 1.004
            easeout 2.0 yoffset 0 yzoom 1.0
            repeat

## Close-up intimate framing (e.g., tense confrontation or romantic beat)
transform stage_closeup:
    subpixel True
    xalign 0.5
    yalign 1.0
    zoom 1.08
    yoffset 42
    alpha 0.0
    parallel:
        ease 0.45 alpha 1.0
    parallel:
        ease 0.45 yoffset 30
    parallel:
        block:
            easein 2.1 yoffset 27 yzoom 1.003
            easeout 2.3 yoffset 30 yzoom 1.0
            repeat

## Subtle expressive micro-reactions
transform react_step_in:
    subpixel True
    ease 0.25 zoom 1.04

transform react_startle:
    subpixel True
    linear 0.06 yoffset -14
    ease 0.14 yoffset 0

transform react_lean_close:
    subpixel True
    ease 0.45 zoom 1.07 yoffset 22

## Background atmospheric drift (very slow cinematic parallax)
transform bg_cinematic:
    subpixel True
    xalign 0.5
    yalign 0.5
    zoom 1.025
    block:
        ease 14.0 xoffset -10 yoffset -4
        ease 14.0 xoffset 10 yoffset 4
        repeat

transform menu_bg_drift:
    subpixel True
    xalign 0.5
    yalign 0.5
    zoom 1.05
    block:
        ease 18.0 xoffset -22 yoffset -8
        ease 18.0 xoffset 22 yoffset 8
        repeat

## Camera shake transitions (proper Ren'Py old_widget/new_widget transitions)
transform shake_light(old_widget, new_widget):
    delay 0.28
    new_widget
    linear 0.05 xoffset -8 yoffset 4
    linear 0.05 xoffset 8 yoffset -4
    linear 0.05 xoffset -5 yoffset 2
    linear 0.05 xoffset 5 yoffset -2
    linear 0.05 xoffset 0 yoffset 0

transform shake_heavy(old_widget, new_widget):
    delay 0.42
    new_widget
    linear 0.04 xoffset -18 yoffset 10
    linear 0.04 xoffset 18 yoffset -12
    linear 0.04 xoffset -14 yoffset -8
    linear 0.04 xoffset 14 yoffset 8
    linear 0.04 xoffset -9 yoffset 4
    linear 0.04 xoffset 9 yoffset -4
    linear 0.04 xoffset -4 yoffset 2
    linear 0.05 xoffset 0 yoffset 0

## Emergency crimson screen pulse
transform alert_vignette_pulse:
    alpha 0.0
    block:
        ease 1.1 alpha 0.28
        ease 1.1 alpha 0.08
        repeat

## Star / dust particle float for main menu & observation scenes
transform dust_float_slow(x_start=0.5, y_start=0.5, dur=12.0):
    subpixel True
    xpos x_start
    ypos y_start
    alpha 0.0
    block:
        parallel:
            linear dur ypos (y_start - 0.14) xpos (x_start + 0.04)
        parallel:
            ease (dur * 0.3) alpha 0.45
            pause (dur * 0.4)
            ease (dur * 0.3) alpha 0.0
        xpos x_start
        ypos y_start
        repeat

## Custom transitions
define flash_red = Fade(0.08, 0.05, 0.35, color="#B8142C")
define flash_white = Fade(0.06, 0.04, 0.28, color="#E8FAFF")
define slow_fade = Fade(0.6, 0.3, 0.8, color="#05080E")
define quick_dissolve = Dissolve(0.25)
define med_dissolve = Dissolve(0.55)
