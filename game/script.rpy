## ============================================================================
## STATION IX — Main Entry Point
## ============================================================================

label start:
    $ hud_visible = False
    $ alert_mode = False
    $ blackout_active = False

    stop music fadeout 0.8
    scene bg docking_bay at bg_cinematic, vfx_glitch_burst

    play sound "audio/sfx/datapad_open.wav"
    pause 0.35

    aria "Docking complete. Welcome to Station IX, Chief Mediator."
    aria "Please enter your first name to log in."

    python:
        _entered = renpy.input("Confirm your first name:", default="Alex", length=18).strip()
        player_name = _entered if _entered else "Alex"

    play sound "audio/sfx/ui_click.wav"
    aria "Confirmed: [player_name] [player_surname]. Level 4 Safety Inspector."
    aria "Orbit is stable. Minor signal static expected near the outer ring."

    pause 0.45
    jump ep1_start
