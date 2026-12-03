## ============================================================================
## STATION IX — Dynamic Multi-Pose Character Sprites (Pixel-Locked Blinking)
## & Background Image Definitions
## ============================================================================

## Backgrounds (1920x1080)
image bg observation_deck = "images/bg/bg_observation_deck.png"
image bg observation_alert = "images/bg/bg_observation_alert.png"
image bg corridor_normal = "images/bg/bg_corridor_normal.png"
image bg corridor_alert = "images/bg/bg_corridor_alert.png"
image bg medbay = "images/bg/bg_medbay.png"
image bg reactor_bay = "images/bg/bg_reactor_bay.png"
image bg mess_hall = "images/bg/bg_mess_hall.png"

## ============================================================================
## DR. ELENA VANCE — 5 Distinct Poses with Natural Blinking
## ============================================================================

image elena neutral:
    "images/sprites/elena/elena_neutral.png"
    choice:
        pause 2.6
    choice:
        pause 3.8
    choice:
        pause 4.9
    "images/sprites/elena/elena_neutral_blink.png"
    pause 0.11
    "images/sprites/elena/elena_neutral.png"
    choice:
        pause 0.14
        "images/sprites/elena/elena_neutral_blink.png"
        pause 0.10
    choice:
        pause 0.01
    repeat

image elena warm:
    "images/sprites/elena/elena_warm.png"
    choice:
        pause 2.8
    choice:
        pause 4.0
    choice:
        pause 5.2
    "images/sprites/elena/elena_warm_blink.png"
    pause 0.11
    repeat

image elena tense:
    "images/sprites/elena/elena_tense.png"
    choice:
        pause 2.2
    choice:
        pause 3.4
    choice:
        pause 4.4
    "images/sprites/elena/elena_tense_blink.png"
    pause 0.10
    repeat

image elena vulnerable:
    "images/sprites/elena/elena_vulnerable.png"
    choice:
        pause 2.5
    choice:
        pause 3.7
    choice:
        pause 4.8
    "images/sprites/elena/elena_vulnerable_blink.png"
    pause 0.13
    repeat

image elena blush:
    "images/sprites/elena/elena_blush.png"
    choice:
        pause 2.1
    choice:
        pause 3.2
    choice:
        pause 4.1
    "images/sprites/elena/elena_blush_blink.png"
    pause 0.11
    repeat

## ============================================================================
## KIRA SOLIS — 5 Distinct Poses with Natural Blinking
## ============================================================================

image kira neutral:
    "images/sprites/kira/kira_neutral.png"
    choice:
        pause 3.0
    choice:
        pause 4.2
    choice:
        pause 5.4
    "images/sprites/kira/kira_neutral_blink.png"
    pause 0.10
    repeat

image kira warm:
    "images/sprites/kira/kira_warm.png"
    choice:
        pause 2.7
    choice:
        pause 3.9
    choice:
        pause 5.0
    "images/sprites/kira/kira_warm_blink.png"
    pause 0.11
    repeat

image kira tense:
    "images/sprites/kira/kira_tense.png"
    choice:
        pause 3.4
    choice:
        pause 4.8
    choice:
        pause 5.8
    "images/sprites/kira/kira_tense_blink.png"
    pause 0.09
    repeat

image kira vulnerable:
    "images/sprites/kira/kira_vulnerable.png"
    choice:
        pause 2.4
    choice:
        pause 3.6
    choice:
        pause 4.6
    "images/sprites/kira/kira_vulnerable_blink.png"
    pause 0.13
    repeat

image kira blush:
    "images/sprites/kira/kira_blush.png"
    choice:
        pause 2.0
    choice:
        pause 3.1
    choice:
        pause 4.0
    "images/sprites/kira/kira_blush_blink.png"
    pause 0.11
    repeat

## ============================================================================
## DIRECTOR MARCUS HALE — 3 Distinct Poses with Natural Blinking
## ============================================================================

image hale neutral:
    "images/sprites/hale/hale_neutral.png"
    choice:
        pause 3.2
    choice:
        pause 4.6
    choice:
        pause 5.8
    "images/sprites/hale/hale_neutral_blink.png"
    pause 0.11
    repeat

image hale tense:
    "images/sprites/hale/hale_tense.png"
    choice:
        pause 2.9
    choice:
        pause 4.1
    choice:
        pause 5.2
    "images/sprites/hale/hale_tense_blink.png"
    pause 0.10
    repeat

image hale smug:
    "images/sprites/hale/hale_smug.png"
    choice:
        pause 3.0
    choice:
        pause 4.3
    choice:
        pause 5.5
    "images/sprites/hale/hale_smug_blink.png"
    pause 0.11
    repeat

## ============================================================================
## TOMAS REYES — 3 Distinct Poses with Natural Blinking
## ============================================================================

image tomas neutral:
    "images/sprites/tomas/tomas_neutral.png"
    choice:
        pause 2.7
    choice:
        pause 3.9
    choice:
        pause 4.9
    "images/sprites/tomas/tomas_neutral_blink.png"
    pause 0.11
    repeat

image tomas warm:
    "images/sprites/tomas/tomas_warm.png"
    choice:
        pause 2.6
    choice:
        pause 3.8
    choice:
        pause 4.8
    "images/sprites/tomas/tomas_warm_blink.png"
    pause 0.11
    repeat

image tomas tense:
    "images/sprites/tomas/tomas_tense.png"
    choice:
        pause 2.3
    choice:
        pause 3.4
    choice:
        pause 4.3
    "images/sprites/tomas/tomas_tense_blink.png"
    pause 0.10
    repeat
