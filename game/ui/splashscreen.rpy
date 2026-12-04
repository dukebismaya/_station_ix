## ============================================================================
## STATION IX — Non-Skippable First-Run Cinematic Splashscreen & GTA-Style Loader
## 1. Minimalist Glitch Disclaimer
## 2. Retro-Style BLACKGLASS STUDIO -> Shatter -> Glitch "By Bismaya"
## 3. Randomized-Duration GTA-V-Style Parallax Character & CG Showcase Loader
## 4. First run: non-skippable; Subsequent runs: [SPACE] skips to Loading Screen
## 5. Fullscreen Lock during Splashscreen -> Stylized Transition -> Key Release
## ============================================================================

default persistent.seen_intro_once = False

init python:
    import random

    _splash_saved_keymap = {}
    _SPLASH_LOCKED_ACTIONS = [
        "toggle_fullscreen",
        "game_menu",
        "dismiss",
        "skip",
        "fast_skip",
        "hide_windows",
        "screenshot",
        "rollback",
        "rollforward",
        "iconify",
    ]

    def splash_enter_fullscreen_and_lock_keys():
        """Forces fullscreen on boot and locks user keys (including F / ESC / Click)
        until the splashscreen completes."""
        try:
            if not _preferences.fullscreen:
                Preference("display", "fullscreen")()
        except Exception:
            pass

        _splash_saved_keymap.clear()
        for act in _SPLASH_LOCKED_ACTIONS:
            if act in config.keymap:
                _splash_saved_keymap[act] = list(config.keymap[act])
                config.keymap[act] = []
        renpy.clear_keymap_cache()

    def splash_release_keys():
        """Restores every standard Ren'Py keybinding immediately after splashscreen."""
        for act, keys in _splash_saved_keymap.items():
            config.keymap[act] = list(keys)
        _splash_saved_keymap.clear()
        renpy.clear_keymap_cache()

    SPLASH_LOAD_SLIDES = [
        {
            "kind": "char",
            "bg": "images/bg/bg_medbay.png",
            "sprite": "images/sprites/elena/elena_warm.png",
            "name": "DR. ELENA VANCE",
            "role": "CHIEF MEDICAL OFFICER // SECTOR 02 BIO-INFIRMARY",
            "accent": "#4CE8D0",
            "dir": 1,
        },
        {
            "kind": "char",
            "bg": "images/bg/bg_corridor_alert.png",
            "sprite": "images/sprites/kira/kira_tense.png",
            "name": "KIRA SOLIS",
            "role": "CORPORATE SECURITY CHIEF // HELIOS TACTICAL",
            "accent": "#FF7B6B",
            "dir": -1,
        },
        {
            "kind": "char",
            "bg": "images/bg/bg_reactor_bay.png",
            "sprite": "images/sprites/tomas/tomas_warm.png",
            "name": "TOMAS REYES",
            "role": "LEAD LIFE-SUPPORT & REACTOR ENGINEER // DECK 03",
            "accent": "#7EB8E6",
            "dir": 1,
        },
        {
            "kind": "char",
            "bg": "images/bg/bg_observation_deck.png",
            "sprite": "images/sprites/hale/hale_smug.png",
            "name": "DIRECTOR MARCUS HALE",
            "role": "STATION DIRECTOR // HELIOS-VANGUARD CORP",
            "accent": "#E8B858",
            "dir": -1,
        },
        {
            "kind": "cg",
            "bg": "images/cg/cg_ep1_blackout_shatter.png",
            "name": "72-HOUR BLACKOUT",
            "role": "EARTH-ORBIT QUANTUM CARRIER SEVERED // HYPERION-IV",
            "accent": "#FF3B5C",
            "dir": 1,
        },
        {
            "kind": "cg",
            "bg": "images/cg/cg_elena_viewport_romance.png",
            "name": "ORBITAL RELAY STATION IX",
            "role": "THREE HUNDRED MILLION KILOMETERS FROM HOME",
            "accent": "#00E5C3",
            "dir": -1,
        },
    ]

    SPLASH_BOOT_MESSAGES = [
        "CALIBRATING HYPERION-IV ORBITAL TELEMETRY...",
        "SYNCING CREW BIO-DOSSIERS & NEURAL CHARTS...",
        "INITIALIZING QUANTUM RELAY DIAGNOSTIC BUS...",
        "STABILIZING DECK 03 O2 SCRUBBER TELEMETRY...",
        "DECRYPTING NEREID-B DEEP-CORE MANIFEST...",
        "ESTABLISHING BRIDGE VIEWPORT LINK...",
    ]


## ============================================================================
## Splashscreen Custom Transforms
## ============================================================================

transform splash_disclaimer_anim:
    subpixel True
    xalign 0.5
    yalign 0.49
    xzoom 0.04
    alpha 0.0
    parallel:
        easeout_cubic 0.48 xzoom 1.0
    parallel:
        easeout_cubic 0.36 alpha 1.0

transform splash_retro_title:
    subpixel True
    xalign 0.5
    yalign 0.48
    alpha 0.0
    xzoom 0.03
    zoom 1.08
    parallel:
        easeout_cubic 0.58 xzoom 1.0
    parallel:
        easeout_cubic 0.45 alpha 1.0
    parallel:
        easeout_cubic 0.90 zoom 1.0

transform splash_flare_bloom:
    subpixel True
    xalign 0.5
    yalign 0.48
    alpha 0.0
    xzoom 0.20
    parallel:
        easeout_cubic 0.65 alpha 0.85
    parallel:
        easeout_cubic 0.80 xzoom 1.15
    ease 1.1 alpha 0.45

transform splash_crack_snap:
    subpixel True
    xalign 0.5
    yalign 0.5
    zoom 1.02
    alpha 0.0
    linear 0.03 alpha 1.0 zoom 1.0
    linear 0.04 xoffset -6 yoffset 4
    linear 0.04 xoffset 5 yoffset -3
    linear 0.04 xoffset 0 yoffset 0

transform splash_title_shatter_out:
    subpixel True
    xalign 0.5
    yalign 0.48
    alpha 1.0
    zoom 1.0
    parallel:
        easeout 0.16 zoom 1.18 alpha 0.0

## Realistic ballistic glass splinter burst + downward gravity arc + tumble spin
transform splash_shard_gravity(sx=960, sy=510, vx=300, vy=-180, drop=560, rot_end=260, dur=1.25, sc=0.95):
    subpixel True
    anchor (0.5, 0.5)
    xpos sx
    ypos sy
    zoom sc
    alpha 0.96
    rotate 0
    parallel:
        easeout_quad dur xpos (sx + vx)
    parallel:
        easeout_quad (dur * 0.28) ypos (sy + vy)
        easein_quad (dur * 0.72) ypos (sy + vy + drop)
    parallel:
        linear dur rotate rot_end
    parallel:
        pause (dur * 0.42)
        ease (dur * 0.58) alpha 0.0

## Stylish Retro Page-Flip Reveal for Large "By Bismaya" Title
transform splash_author_pageflip_in:
    subpixel True
    xalign 0.5
    yalign 0.52
    alpha 0.0
    xzoom 0.02
    zoom 1.06
    pause 0.34
    parallel:
        easeout_cubic 0.52 xzoom 1.0
    parallel:
        easeout_cubic 0.38 alpha 1.0
    parallel:
        easeout_cubic 0.85 zoom 1.0

## GTA-V-Style Opposite Parallax Motion (Background Pans One Way, Character Glides Opposite)
transform gta_bg_pan(direction=1):
    subpixel True
    xalign 0.5
    yalign 0.5
    zoom 1.12
    xoffset (-34 * direction)
    linear 3.6 xoffset (34 * direction) zoom 1.16

transform gta_char_glide(direction=1):
    subpixel True
    xalign (0.64 if direction > 0 else 0.36)
    yalign 1.0
    zoom 1.04
    xoffset (48 * direction)
    alpha 0.0
    parallel:
        easeout_cubic 0.45 alpha 1.0
    parallel:
        linear 3.6 xoffset (-48 * direction) zoom 1.09

transform gta_cg_drift(direction=1):
    subpixel True
    xalign 0.5
    yalign 0.5
    zoom 1.06
    xoffset (-22 * direction)
    linear 3.6 xoffset (22 * direction) zoom 1.14

transform gta_caption_slide:
    subpixel True
    alpha 0.0
    xoffset -26
    pause 0.18
    parallel:
        easeout_cubic 0.36 alpha 1.0
    parallel:
        easeout_cubic 0.38 xoffset 0

transform splash_skip_hint_pulse:
    alpha 0.85
    block:
        ease 1.2 alpha 0.45
        ease 1.2 alpha 0.90
        repeat

define splash_cut_glitch = Fade(0.08, 0.04, 0.25, color="#040A14")
define splash_to_menu = Fade(0.24, 0.10, 0.65, color="#03070E")
define config.end_splash_transition = Fade(0.18, 0.08, 0.72, color="#03070E")


## ============================================================================
## Self-Timing Modal Key-Lock Wait Screen (Never Freezes, Blocks F/ESC/Clicks)
## On subsequent runs (allow_skip=True), [SPACE] skips directly to Loading Screen
## ============================================================================
screen splash_wait(dur=2.0, allow_skip=False):
    modal True
    zorder 999

    timer dur action Return("timeout")

    key "K_f" action NullAction()
    key "K_F" action NullAction()
    key "K_ESCAPE" action NullAction()
    key "K_RETURN" action NullAction()
    key "K_KP_ENTER" action NullAction()
    key "alt_K_RETURN" action NullAction()
    key "alt_K_KP_ENTER" action NullAction()
    key "mouseup_1" action NullAction()
    key "mouseup_3" action NullAction()
    key "K_h" action NullAction()
    key "K_H" action NullAction()

    if allow_skip:
        key "K_SPACE" action Return("skip")

        frame at splash_skip_hint_pulse:
            xalign 0.975
            ypos 28
            background Solid("#081422C8")
            padding (18, 9)
            hbox:
                spacing 10
                yalign 0.5
                add Solid("#00E5C3", xsize=7, ysize=7) yalign 0.5
                text "PRESS [[SPACE] TO SKIP INTRO" size 14 bold True color "#9ED4E8" kerning 2.2
    else:
        key "K_SPACE" action NullAction()


## ============================================================================
## Beat 1: Minimalist Glitch Disclaimer Screen
## ============================================================================
screen splash_disclaimer():
    zorder 500
    add Solid("#020408")
    add "images/ui/dark_vignette.png"

    vbox at splash_disclaimer_anim, vfx_glitch_burst:
        xalign 0.5
        yalign 0.49
        xsize 1020
        spacing 18

        hbox:
            xalign 0.5
            spacing 10
            add Solid("#00E5C3", xsize=8, ysize=8) at ui_pulse_beacon yalign 0.5
            text "CONTENT ADVISORY  //  VIEWER DISCRETION" size 17 bold True color "#00E5C3" kerning 4.0

        add Solid("#00E5C355", xsize=420, ysize=2) at ui_divider_grow xalign 0.5

        text "STATION IX is a work of mature deep-space fiction containing intense sci-fi thriller scenarios, stylized visual glitch/strobe effects, and slow-burn adult romance." xalign 0.5 textalign 0.5 size 24 color "#DCEAF6" line_spacing 9

        text "All characters, corporations, and events depicted are entirely fictional." xalign 0.5 textalign 0.5 size 18 color "#7CA0B8" kerning 1.4


## ============================================================================
## Beat 2A: Retro Page-Flip Studio Title — BLACKGLASS STUDIO
## ============================================================================
screen splash_studio_intro():
    zorder 500
    add Solid("#010306")
    add "images/ui/dark_vignette.png"
    add "images/ui/splash/retro_flare.png" at splash_flare_bloom

    ## Retro cinema top & bottom matte bars
    add Solid("#000000", xsize=1920, ysize=68) ypos 0
    add Solid("#000000", xsize=1920, ysize=68) yalign 1.0

    vbox at splash_retro_title:
        spacing 14

        text "A  DEEP-SPACE  INTERACTIVE  EXPERIENCE":
            xalign 0.5
            size 16
            bold True
            color "#7CA6C0"
            kerning 6.5

        text "BLACKGLASS STUDIO":
            xalign 0.5
            font "fonts/Exo2-ExtraBold.ttf"
            size 92
            color "#F4FAFF"
            kerning 15.0
            outlines [(3, "#00E5C355", 0, 0), (2, "#02050A", 0, 3)]

        add Solid("#00E5C3", xsize=560, ysize=2) at ui_divider_grow xalign 0.5


## ============================================================================
## Beat 2B: Spiderweb Tempered Glass Impact Fracture (0.24s)
## ============================================================================
screen splash_studio_crack():
    zorder 500
    add Solid("#010306")
    add "images/ui/dark_vignette.png"
    add Solid("#000000", xsize=1920, ysize=68) ypos 0
    add Solid("#000000", xsize=1920, ysize=68) yalign 1.0

    vbox:
        xalign 0.5
        yalign 0.48
        spacing 14
        text "A  DEEP-SPACE  INTERACTIVE  EXPERIENCE" xalign 0.5 size 16 bold True color "#7CA6C0" kerning 6.5
        text "BLACKGLASS STUDIO" xalign 0.5 font "fonts/Exo2-ExtraBold.ttf" size 92 color "#F4FAFF" kerning 15.0
        add Solid("#00E5C3", xsize=560, ysize=2) xalign 0.5

    add "images/ui/splash/glass_crack_web.png" at splash_crack_snap


## ============================================================================
## Beat 2C: Realistic Gravity Glass Shatter + Retro Page-Flip LARGE "By Bismaya"
## ============================================================================
screen splash_studio_shatter():
    zorder 500
    add Solid("#010306")
    add "images/ui/dark_vignette.png"
    add Solid("#000000", xsize=1920, ysize=68) ypos 0
    add Solid("#000000", xsize=1920, ysize=68) yalign 1.0

    ## Shattering title + fracturing glass web blowing outward
    text "BLACKGLASS STUDIO" at splash_title_shatter_out, vfx_glitch_burst:
        font "fonts/Exo2-ExtraBold.ttf"
        size 92
        color "#F4FAFF"
        kerning 15.0
    add "images/ui/splash/glass_crack_web.png" at splash_title_shatter_out

    ## 10 Asymmetric jagged translucent shards with explosive scatter + downward gravity arc
    add "images/ui/splash/shard_real_1.png" at splash_shard_gravity(840, 495, -480, -210, 680, -310, 1.25, 1.05)
    add "images/ui/splash/shard_real_2.png" at splash_shard_gravity(1080, 490, 510, -195, 690, 340, 1.20, 1.00)
    add "images/ui/splash/shard_real_3.png" at splash_shard_gravity(720, 520, -610, -90, 620, -260, 1.32, 0.88)
    add "images/ui/splash/shard_real_4.png" at splash_shard_gravity(1200, 515, 590, -110, 650, 290, 1.28, 0.92)
    add "images/ui/splash/shard_real_5.png" at splash_shard_gravity(920, 470, -240, -290, 760, -410, 1.35, 0.78)
    add "images/ui/splash/shard_real_6.png" at splash_shard_gravity(1010, 475, 270, -275, 740, 380, 1.30, 0.82)
    add "images/ui/splash/shard_real_7.png" at splash_shard_gravity(880, 540, -350, -60, 580, -220, 1.15, 0.70)
    add "images/ui/splash/shard_real_8.png" at splash_shard_gravity(1050, 545, 360, -70, 590, 240, 1.18, 0.72)
    add "images/ui/splash/shard_real_9.png" at splash_shard_gravity(960, 510, -110, -230, 720, -350, 1.22, 0.60)
    add "images/ui/splash/shard_real_10.png" at splash_shard_gravity(975, 525, 145, -180, 660, 310, 1.16, 0.58)

    ## Retro Page-Flip Reveal: LARGE "By Bismaya" on Deep Dark Canvas
    vbox at splash_author_pageflip_in, vfx_glitch_burst:
        spacing 16

        text "A  FILM-INSPIRED  SCI-FI  THRILLER":
            xalign 0.5
            size 16
            bold True
            color "#6A94AE"
            kerning 6.0

        text "By Bismaya":
            xalign 0.5
            font "fonts/Exo2-ExtraBold.ttf"
            size 96
            color "#F2FCFF"
            kerning 9.0
            outlines [(3, "#00E5C399", -3, 0), (3, "#FF3B5C88", 3, 0), (2, "#010306", 0, 3)]

        add Solid("#00E5C3", xsize=380, ysize=2) at ui_divider_grow xalign 0.5

        text "CREATED  &  DIRECTED":
            xalign 0.5
            size 17
            bold True
            color "#8BB6CE"
            kerning 6.2


## ============================================================================
## Beat 3: GTA-V-Style Dynamic Parallax Character & CG Showcase Loader
## ============================================================================
screen splash_loading_slide(slide):
    zorder 500

    add Solid("#020408")

    if slide["kind"] == "char":
        add Transform(slide["bg"], xsize=1920, ysize=1080, fit="cover") at gta_bg_pan(slide["dir"]), vfx_cinematic_grade(0.38, 0.18, 0.014)
        add Solid("#03081255")
        add slide["sprite"] at gta_char_glide(slide["dir"])
    else:
        add Transform(slide["bg"], xsize=1920, ysize=1080, fit="cover") at gta_cg_drift(slide["dir"]), vfx_cinematic_grade(0.34, 0.20, 0.014)

    ## Cinematic letterbox framing & dark lower gradient for telemetry readability
    add Solid("#02050AE6", xsize=1920, ysize=56) ypos 0
    add Solid("#02050AF0", xsize=1920, ysize=150) yalign 1.0

    ## Upper-left sleek character/world dossier card
    vbox at gta_caption_slide:
        xpos 72
        ypos 98
        spacing 6

        hbox:
            spacing 10
            yalign 0.5
            add Solid(slide["accent"], xsize=9, ysize=9) at ui_pulse_beacon yalign 0.5
            text slide["role"] size 15 bold True color slide["accent"] kerning 3.0

        text slide["name"]:
            font "fonts/Exo2-ExtraBold.ttf"
            size 54
            color "#F4FAFF"
            kerning 5.0
            outlines [(2, "#02050A", 0, 2)]

        add Solid(slide["accent"], xsize=240, ysize=3) at ui_divider_grow


screen splash_loading_hud(pct=0, boot_msg="INITIALIZING STATION IX..."):
    zorder 520

    frame:
        xalign 0.5
        yalign 0.965
        xsize 1780
        ysize 84
        background None
        padding (0, 0)

        hbox:
            xfill True
            yalign 0.5
            spacing 24

            ## Left: Spinning orbital icon + live system boot readout
            hbox:
                spacing 16
                yalign 0.5
                fixed:
                    xsize 46
                    ysize 46
                    add "images/ui/holo_ring_inner.png" at ui_ring_spin_cw(6.0, 0.85) pos (23, 23) zoom 0.075
                vbox:
                    spacing 3
                    text "STATION IX  //  EPISODE 01: DEAD SIGNAL" size 14 bold True color "#00E5C3" kerning 3.0
                    text boot_msg size 18 bold True color "#DCEAF6" kerning 1.8

            ## Right: Smooth animated loading bar + percentage
            vbox:
                xalign 1.0
                yalign 0.5
                spacing 6
                hbox:
                    xsize 420
                    text "LOADING ORBITAL ASSETS" size 13 bold True color "#7AA0B8" kerning 2.2
                    text ("{}%".format(int(pct))) xalign 1.0 size 15 bold True color "#78FFEE" kerning 1.4
                bar:
                    value AnimatedValue(value=pct, range=100, delay=0.40)
                    xsize 420
                    ysize 10
                    left_bar Solid("#00E5C3")
                    right_bar Solid("#102234")


## ============================================================================
## Master Splashscreen Label (Runs Automatically Before Main Menu)
## ============================================================================
label splashscreen:
    $ splash_enter_fullscreen_and_lock_keys()
    $ _can_skip_intro = bool(getattr(persistent, "seen_intro_once", False))
    scene black

    ## 1. Minimalist Glitch Disclaimer
    play sound "audio/sfx/comms_static.wav"
    show screen splash_disclaimer with Dissolve(0.35)
    call screen splash_wait(3.4, _can_skip_intro)
    if _return == "skip":
        hide screen splash_disclaimer
        jump splash_loading_phase

    hide screen splash_disclaimer with splash_cut_glitch
    call screen splash_wait(0.25, _can_skip_intro)
    if _return == "skip":
        jump splash_loading_phase

    ## 2. Retro Page-Flip Opening Title: BLACKGLASS STUDIO -> Crack -> Shatter -> Large "By Bismaya"
    play sound "audio/sfx/studio_bass_swell.wav"
    show screen splash_studio_intro with Dissolve(0.32)
    call screen splash_wait(2.25, _can_skip_intro)
    if _return == "skip":
        hide screen splash_studio_intro
        stop sound fadeout 0.15
        jump splash_loading_phase

    hide screen splash_studio_intro
    play sound "audio/sfx/glass_shatter_glitch.wav"
    show screen splash_studio_crack
    call screen splash_wait(0.24, False)

    hide screen splash_studio_crack
    show screen splash_studio_shatter
    call screen splash_wait(3.15, _can_skip_intro)
    if _return == "skip":
        hide screen splash_studio_shatter
        stop sound fadeout 0.15
        jump splash_loading_phase

    hide screen splash_studio_shatter with Dissolve(0.45)
    call screen splash_wait(0.20, False)

label splash_loading_phase:
    ## 3. Randomized-Duration GTA-V-Style Dynamic Character & CG Showcase Loader
    python:
        _total_load = random.uniform(6.2, 9.6)
        _pool = list(SPLASH_LOAD_SLIDES)
        random.shuffle(_pool)
        _num_slides = 3 if _total_load < 7.6 else 4
        _chosen_slides = _pool[:_num_slides]
        _step_dur = _total_load / float(_num_slides)
        _boot_msgs = list(SPLASH_BOOT_MESSAGES)
        random.shuffle(_boot_msgs)

    $ _slide_idx = 0
    while _slide_idx < _num_slides:
        $ _cur_slide = _chosen_slides[_slide_idx]
        $ _pct_target = int(round((float(_slide_idx + 1) / float(_num_slides)) * 96.0))
        $ _cur_msg = _boot_msgs[_slide_idx % len(_boot_msgs)]
        hide screen splash_loading_slide
        show screen splash_loading_slide(_cur_slide)
        show screen splash_loading_hud(_pct_target, _cur_msg)
        with Dissolve(0.55)
        call screen splash_wait(_step_dur, False)
        $ _slide_idx += 1

    ## Final 100% Lock + Mark Intro Seen for Future Launches + Stylized Transition
    $ persistent.seen_intro_once = True
    show screen splash_loading_hud(100, "STATION IX SYSTEMS ONLINE // ENTERING BRIDGE")
    play sound "audio/sfx/boot_chime.wav"
    call screen splash_wait(0.65, False)

    hide screen splash_loading_hud
    hide screen splash_loading_slide
    scene black with splash_to_menu

    ## Cleanly restore ALL keys (F, ESC, Click, etc.) before Main Menu opens
    $ splash_release_keys()
    return
