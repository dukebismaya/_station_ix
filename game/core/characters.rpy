## ============================================================================
## STATION IX — Character Definitions & Speaker Focus Accent Callbacks
## ============================================================================

init python:
    SPEAKER_ACCENTS = {
        "mc": "#00E5C3",
        "elena": "#4CE8D0",
        "kira": "#FF645A",
        "hale": "#E8B858",
        "tomas": "#7EB8E6",
        "priya": "#F2B84B",
        "aria": "#8CF4FF",
        "comms": "#FFB020",
        "narrator": "#4A6580",
        "thought": "#6889A8",
    }

    def make_speaker_cb(tag):
        def _cb(event, interact=True, **kwargs):
            if event == "show":
                store.current_speaker_tag = tag
                store.current_speaker_accent = SPEAKER_ACCENTS.get(tag, "#00E5C3")
        return _cb

## Main & Supporting Characters
define mc = Character(
    "[player_name]",
    who_color="#00E5C3",
    what_color="#F0F6FC",
    callback=make_speaker_cb("mc")
)

define elena = Character(
    "Dr. Elena Vance",
    who_color="#4CE8D0",
    what_color="#F2F8FC",
    callback=make_speaker_cb("elena")
)

define kira = Character(
    "Kira Solis",
    who_color="#FF7B6B",
    what_color="#F2F8FC",
    callback=make_speaker_cb("kira")
)

define hale = Character(
    "Director Marcus Hale",
    who_color="#E8B858",
    what_color="#F2F8FC",
    callback=make_speaker_cb("hale")
)

define tomas = Character(
    "Tomas Reyes",
    who_color="#7EB8E6",
    what_color="#F2F8FC",
    callback=make_speaker_cb("tomas")
)

define priya = Character(
    "Dr. Priya Nair",
    who_color="#F2B84B",
    what_color="#F6F2E8",
    callback=make_speaker_cb("priya")
)

define aria = Character(
    "A.R.I.A. // STATION AI",
    who_color="#8CF4FF",
    what_color="#C8F4FF",
    what_prefix="« ",
    what_suffix=" »",
    callback=make_speaker_cb("aria")
)

define comms = Character(
    "STATION INTERCOM",
    who_color="#FFB020",
    what_color="#FFE8BA",
    callback=make_speaker_cb("comms")
)

define thought = Character(
    None,
    what_color="#B4C8DC",
    what_italic=True,
    callback=make_speaker_cb("thought")
)

define narrator = Character(
    None,
    what_color="#DCE7F2",
    callback=make_speaker_cb("narrator")
)
