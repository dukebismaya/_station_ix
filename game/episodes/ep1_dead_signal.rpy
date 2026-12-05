## ============================================================================
## STATION IX — EPISODE 01: DEAD SIGNAL (Hours 72 -> 58)
## ============================================================================

label ep1_start:

    ## Non-Skippable Cinematic Episode 1 Title Card
    window hide
    scene black
    show screen episode_title_card("EPISODE 01", "DEAD SIGNAL", "ORBITAL RELAY STATION IX // HYPERION-IV")
    call screen cutscene_lock(4.1)
    hide screen episode_title_card

    ## ------------------------------------------------------------------------
    ## SCENE 1: OBSERVATION DECK — HYPERION-IV
    ## ------------------------------------------------------------------------
    $ set_location("OBSERVATION DECK // SECTOR 01")
    $ hud_visible = True
    $ alert_mode = False
    $ blackout_active = False
    $ station_o2 = 96
    $ crew_morale = 74

    play music "audio/bgm/bgm_station_calm.mp3" fadein 1.8
    show screen vfx_orbital_dust
    show screen cinematic_letterbox
    scene bg observation_deck at bg_cinematic with slow_fade

    window hide
    call screen kinetic_caption("ORBITAL RELAY STATION IX — 41,200 KM ABOVE HYPERION-IV", "DAY 01 // SAFETY INSPECTOR ARRIVAL", style_mode="tactical", accent="#00E5C3", auto_dur=2.6)
    hide screen cinematic_letterbox

    thought "Twelve days on a cramped shuttle, and I'm finally here. Outside the glass, Hyperion-IV fills half the sky."
    thought "Three power failures in six weeks. Half the sick bay full. Something on this station is broken."

    play sound "audio/sfx/airlock_hiss.wav"
    play music "audio/bgm/bgm_tension_corporate.mp3" fadeout 1.2 fadein 1.2
    pause 0.25

    show hale neutral at stage_left, focus_on
    show kira neutral at stage_right, focus_off

    hale "[player_name] Mercer. Glad you made it. Sorry for the quiet welcome—it's been a rough week."

    show hale neutral at pos_left, focus_off
    show kira tense at pos_right, focus_on

    thought "Marcus Hale smiles like a smooth politician. The woman behind him doesn't smile at all—hand resting right near her stun baton."

    show kira neutral at pos_right, focus_off
    show hale smug at pos_left, focus_on

    hale "Meet Kira Solis, Chief of Security. She keeps eighty-four tired crew members from killing each other."

    show hale neutral at pos_left, focus_off
    show kira neutral at pos_right, focus_on

    kira "Mercer. Your papers say routine power check. Funny—headquarters doesn't send a crisis fixer just for flickering lights."

    show kira neutral at pos_right, focus_off

    menu:
        "How do you answer them?"

        "{color=#00E5C3}DIRECT  //{/color}  \"Clean stations don't greet an inspector with armed guards.\"":
            $ adjust_affinity("kira", 1)
            $ adjust_affinity("hale", 1)
            $ flag_kira_respected = True
            mc "Funny. Stations with nothing to hide don't greet an inspector with armed security."
            show kira warm at pos_right, focus_on
            kira "Fair point. Good to know you pay attention."
            show kira neutral at pos_right, focus_off
            show hale smug at pos_left, focus_on
            hale "Chief Solis just takes safety seriously, [player_name]."

        "{color=#68D8FF}CALM  //{/color}  \"I just want your crew safe until the next shuttle arrives.\"":
            $ adjust_affinity("kira", 1)
            $ adjust_morale(2)
            mc "Three blackouts in six weeks is dangerous. I'm not here to punish anyone—I just want eighty-four people alive."
            show kira neutral at pos_right, focus_on
            kira "Easy talk up here. Let's see if you stay calm down in the engine bay."
            show kira neutral at pos_right, focus_off
            show hale neutral at pos_left, focus_on
            hale "Good attitude. You and Dr. Vance will get along."

        "{color=#E8B858}PUSH HALE  //{/color}  \"Skip the tour. Tell me about the missing drill reports.\"":
            $ adjust_affinity("hale", 2)
            $ flag_probed_hale = True
            mc "Let's skip the small talk, Director. Your moon drill logs are missing, and sick bay visits just jumped. What's going on?"
            show hale tense at pos_left, focus_on
            hale "Space storms mess up our radio every winter, [player_name]. And the crew just has cabin fever. Nothing unusual."
            show hale neutral at pos_left, focus_off

    show hale neutral at pos_left, focus_on
    hale "Come on. I'll pull up the logs before we—"

    ## ------------------------------------------------------------------------
    ## SCENE 2: DEAD SIGNAL — THE 72-HOUR BLACKOUT (CINEMATIC SEQUENCE)
    ## ------------------------------------------------------------------------
    stop music fadeout 0.25
    hide screen vfx_orbital_dust
    play sound "audio/sfx/hull_shudder.wav"
    with shake_heavy

    window hide
    hide hale
    hide kira
    play sound "audio/sfx/comms_static.wav"
    play sound "audio/sfx/alert_klaxon.wav"

    $ alert_mode = True
    $ set_blackout_time(72, 0)
    $ station_o2 = 88
    $ set_deck_status("obs", "ALERT")
    $ set_deck_status("corridor", "ALERT")
    $ set_deck_status("reactor", "CRITICAL")
    $ set_deck_status("exec", "LOCKDOWN")

    play music "audio/bgm/bgm_panic_blackout.mp3" fadein 0.7
    show screen vfx_alert_sweep
    show screen cinematic_letterbox
    scene cg ep1_blackout_shatter at cam_shockwave_impact, vfx_glitch_burst with cut_crimson
    call screen kinetic_caption("EARTH SIGNAL LOST — 72-HOUR BLACKOUT", "RED ALERT // DECK 03 OXYGEN TANK LEAKING", style_mode="alert", auto_dur=2.6)

    thought "The floor slams under our boots! Across the deck, the Earth comms screen shatters into red static and dies."

    aria "Warning. Earth radio link lost. Backup relay offline."
    aria "Blackout time: seventy-two hours. Warning: Deck 3 oxygen tank 3B is losing pressure."

    $ unlock_log("log_blackout_alert")

    ## Quick cinematic strobe cut before returning to character dialogue
    scene bg observation_alert_alt at cam_snap_in with cut_flash
    pause 0.35
    hide screen cinematic_letterbox
    scene bg observation_alert at cam_handheld_alert with shot_dissolve
    show hale tense at stage_left, focus_on
    show kira tense at stage_right, focus_off

    hale "Damn it—the solar storm hit early!"
    thought "He yells loud enough for everyone to hear... while casually checking his watch."

    show hale tense at pos_left, focus_off
    show kira tense at pos_right, focus_on

    kira "Earth is gone, Director! And Deck 3 just lost eight percent air in one minute—no storm does that!"

    show kira tense at pos_right, focus_off
    show hale tense at pos_left, focus_on

    hale "Seal the top deck! I'm locking down the Executive Wing to protect the core. Kira, keep everyone out of the lower decks—that's an order!"

    hide hale with quick_dissolve
    play sound "audio/sfx/airlock_hiss.wav"
    with shake_light
    call screen kinetic_caption("EXECUTIVE LIFT SEALED // DIRECTOR HALE OFFLINE", "OVERRIDE CODE: HALE-09", style_mode="alert", accent="#FF3B5C", auto_dur=1.8)

    show kira tense at stage_center, focus_on
    thought "The heavy titanium lift doors slam shut in our faces. Kira stares at the locked door, jaw tight."

    kira "Don't move, Mercer."
    mc "Your boss just hid behind a steel wall while Deck 3 runs out of air. Guard an empty door, or come help me fix it."

    show kira tense at pos_center, react_startle
    kira "You don't give orders here."
    mc "I'm not giving orders. I'm trying to keep eighty-four people breathing."

    ## ------------------------------------------------------------------------
    ## SCENE 3: CORRIDOR STANDOFF — KIRA SOLIS
    ## ------------------------------------------------------------------------
    $ set_location("CENTRAL SPINE CORRIDOR // SECTOR 02")
    $ set_blackout_time(71, 44)
    play sound "audio/sfx/airlock_hiss.wav"
    play music "audio/bgm/bgm_tension_corporate.mp3" fadeout 0.9 fadein 0.9
    scene bg corridor_dim at cam_snap_in with shot_dissolve
    pause 0.3
    show screen cinematic_letterbox
    scene cg ep1_corridor_standoff at cam_dutch_tension, vfx_action_grit(0.72) with cut_crimson
    call screen kinetic_caption("CENTRAL CORRIDOR // SECURITY STANDOFF", "TRUST NOBODY IN THE DARK", style_mode="tactical", accent="#FF7B6B", auto_dur=2.2)

    thought "Halfway down the hall, Kira steps right into my path—hand snapping onto her electric baton."

    kira "Hold it."
    kira "You dock twelve hours ago. Suddenly Earth goes dark and our air breaks. Give me one reason not to lock you in a cell."

    hide screen cinematic_letterbox
    scene bg corridor_alert at cam_handheld_alert with shot_dissolve
    show kira tense at stage_closeup, focus_on

    menu:
        "Kira isn't joking. What do you say?"

        "{color=#00E5C3}SHOW PROOF  //{/color}  \"Check the weather scan. There is no storm. Someone cut comms inside.\"":
            $ adjust_affinity("kira", 2)
            $ flag_kira_respected = True
            $ flag_found_relay_override = True
            mc "Check your wrist screen, Solis. Space weather is totally calm. No storm killed our radio—someone turned it off from inside."
            show kira vulnerable at pos_closeup, focus_on
            thought "She taps her cuff. Her eyes widen as the numbers load."
            kira "...Weather is normal. And the shutdown came from an Executive key."
            mc "Still want to arrest me?"
            show kira warm at pos_closeup, focus_on
            kira "No. Which means we've got a much bigger problem. Let's go—I've got your back."

        "{color=#68D8FF}STAY CALM  //{/color}  \"Easy, Kira. Fighting here won't save our air.\"":
            $ adjust_affinity("kira", 1)
            $ adjust_morale(3)
            mc "Look at my hands—no weapon, no keys. Fighting in a hallway while Deck 3 leaks air helps nobody."
            show kira neutral at pos_closeup, focus_on
            kira "You've got cold nerves, Mercer."
            mc "Useful in a crisis. Coming?"
            kira "Right behind you. Try anything funny and you hit the floor."

        "{color=#FF7B6B}PUSH BACK  //{/color}  \"Arrest me if you want—and watch the crew choke.\"":
            $ adjust_affinity("kira", -1)
            $ flag_kira_defied = True
            mc "Go ahead, cuff me. Leave the engineer alone with a broken air tank. See how much your badge matters when people pass out."
            show kira tense at pos_closeup, focus_on
            kira "Don't lecture me about this crew. Move—and stay in my sight."

    ## MINI-GAME 1: Quantum Relay Signal Tuner (Expose Hale's Auth Token)
    mc "Wait ten seconds. There's a live cable port on this wall—let's see whose ID really cut the radio."
    play music "audio/bgm/bgm_minigame_focus.mp3" fadeout 0.5 fadein 0.5
    window hide
    call screen mg_signal_tuner
    if _return == "solved":
        $ mg_signal_solved = True
        $ flag_found_relay_override = True
        $ adjust_affinity("kira", 2)
        $ unlock_log("log_relay_decrypt")
        with cut_cyan_shock
        show kira vulnerable at pos_closeup, focus_on
        thought "The static clears—stamped right over the kill switch: KEY HALE-09."
        kira "Hale pulled the plug himself. Okay, Mercer—I'm with you. Let's move."
    else:
        $ flag_found_relay_override = True
        $ unlock_log("log_relay_decrypt")
        show kira neutral at pos_closeup, focus_on
        kira "An Executive shutdown code. Whatever Hale is hiding, we're finding it tonight."

    ## ------------------------------------------------------------------------
    ## SCENE 4: REACTOR & O2 SCRUBBER BAY — SABOTAGE ON DECK 3
    ## ------------------------------------------------------------------------
    $ set_location("REACTOR & O2 SCRUBBER BAY // DECK 03")
    $ set_blackout_time(71, 18)
    $ station_o2 = 81
    play sound "audio/sfx/airlock_hiss.wav"
    play music "audio/bgm/bgm_action_reactor.mp3" fadeout 0.7 fadein 0.7
    show screen vfx_reactor_sparks
    scene bg reactor_bay at cam_handheld_alert with med_dissolve
    call screen kinetic_caption("DECK 03 // REACTOR & AIR SCRUBBER BAY", "O2 PRESSURE FALLING — STACK 3B CRITICAL", style_mode="alert", accent="#FFB020", auto_dur=2.1)

    thought "Hot steam blasts our faces as the doors slide open. Giant oxygen pipes rattle overhead, leaking white mist."

    show tomas tense at stage_left, focus_on
    show kira neutral at stage_right, focus_off

    tomas "Finally! Tell me you brought tools and not a corporate clipboard!"
    mc "[player_name] Mercer, Safety Mediation. How bad is it, Tomas?"
    tomas "Bad! We're losing air every three minutes—and look what I found inside the pipe!"

    show tomas neutral at pos_left, focus_on
    tomas "A burnt bypass chip. Someone crawled in here and rigged the tank to leak slowly on purpose."

    show tomas neutral at pos_left, focus_off
    show kira tense at pos_right, focus_on

    kira "Sabotage. Why leak the air slowly instead of blowing the whole tank?"
    mc "Emergency rule 14. If station air drops below forty percent, the auto-SOS beacon fires to Earth—even if Hale blocks comms."

    show kira vulnerable at pos_right, focus_on
    kira "Someone on this crew risked choking all of us... just to call for help."

    show kira tense at pos_right, focus_off
    show tomas tense at pos_left, focus_on

    tomas "Talk later! This pipe's about to blow! I can weld it shut right now to save air—but it burns the chip so we lose proof."
    tomas "Or you hold the valves steady while I pull the chip intact. Costs us a bit of air. Your call!"

    menu:
        "Stack 3B is leaking fast. What's the call?"

        "{color=#FFB020}KEEP EVIDENCE  //{/color}  \"Pull the chip out clean. I'll hold the valves!\"":
            $ flag_scrubber_evidence = True
            $ adjust_o2(-4)
            $ adjust_affinity("tomas", 2)
            $ adjust_affinity("elena", 1)
            mc "Save the chip! Without proof, Hale blames an accident and covers it up. I've got the valves!"
            ## MINI-GAME 2: Deck 3 O2 Scrubber Pressure Control
            window hide
            call screen mg_o2_pressure
            if _return == "solved":
                $ mg_o2_solved = True
                $ adjust_o2(6)
                $ adjust_affinity("tomas", 1)
                tomas "Nice hands! You kept every single pipe in the green!"
            play sound "audio/sfx/airlock_hiss.wav"
            show screen cinematic_letterbox
            scene cg ep1_valve_action at cam_dutch_tension, vfx_thermal_steam(0.90) with shake_light
            call screen kinetic_caption("EVIDENCE RECOVERED // STACK 3B SEALED", "SABOTAGE CHIP SECURED", style_mode="tactical", accent="#FFB020", auto_dur=2.0)
            thought "Burning steam blasts my sleeves as I crank the wheel hard while Tomas yanks the chip free!"
            tomas "Got it! Chip's safe, leak stopped!"
            hide screen cinematic_letterbox
            scene bg reactor_bay at cam_handheld_alert with shot_dissolve
            show tomas warm at stage_left, focus_on
            show kira neutral at stage_right, focus_off
            $ set_deck_status("reactor", "STRAINED")
            $ unlock_log("log_scrubber_forensics")
            tomas "Respect, [player_name]. Most corporate suits would've run from that steam."
            show tomas warm at pos_left, focus_off
            show kira neutral at pos_right, focus_on
            kira "Gutsy move. Losing that air hurts—but at least we have hard proof."

        "{color=#00E5C3}SAVE AIR FIRST  //{/color}  \"Weld it shut right now! We need every breath!\"":
            $ flag_scrubber_fast_patch = True
            $ adjust_o2(4)
            $ adjust_morale(5)
            $ adjust_affinity("kira", 1)
            $ adjust_affinity("tomas", 1)
            mc "Weld it shut now! Proof means nothing if the crew runs out of air tomorrow!"
            ## MINI-GAME 2: Deck 3 O2 Scrubber Pressure Control
            window hide
            call screen mg_o2_pressure
            if _return == "solved":
                $ mg_o2_solved = True
                $ adjust_o2(6)
                $ adjust_affinity("tomas", 1)
                tomas "Rock steady! Kept the pressure perfect while I lit the torch!"
            play sound "audio/sfx/airlock_hiss.wav"
            show screen cinematic_letterbox
            scene cg ep1_weld_seal at cam_snap_in, vfx_thermal_steam(1.0) with cut_flash
            call screen kinetic_caption("MANIFOLD WELDED // AIR PRESSURE SAVED", "+6 HOURS BREATHABLE OXYGEN", style_mode="tactical", accent="#00E5C3", auto_dur=2.0)
            thought "Blue plasma sparks light up the room as Tomas melts the leak shut. The alarms finally quiet down."
            tomas "Sealed tight! You just bought us six extra hours of air!"
            hide screen cinematic_letterbox
            scene bg reactor_bay at cam_handheld_alert with shot_dissolve
            show tomas warm at stage_left, focus_off
            show kira warm at stage_right, focus_on
            $ set_deck_status("reactor", "STABILIZED")
            kira "Smart call. Survival first. I like how you think."

    show kira neutral at pos_right, focus_on
    kira "I'm searching the air ducts for whoever planted that chip. Go check Medbay—Dr. Vance has sick crew waiting."

    hide kira with quick_dissolve
    hide tomas with quick_dissolve

    ## ------------------------------------------------------------------------
    ## SCENE 5: LATE-NIGHT MEDBAY — DR. ELENA VANCE
    ## ------------------------------------------------------------------------
    $ set_location("MEDBAY & BIO-INFIRMARY // SECTOR 02")
    $ set_blackout_time(66, 40)
    $ alert_mode = False
    $ set_deck_status("obs", "DEGRADED")
    $ set_deck_status("corridor", "NOMINAL")
    $ set_deck_status("medbay", "STRAINED")

    stop music fadeout 1.2
    hide screen vfx_reactor_sparks
    hide screen vfx_alert_sweep
    scene black with slow_fade
    pause 0.4
    play music "audio/bgm/bgm_medbay_intimate.mp3" fadein 1.8
    show screen vfx_orbital_dust
    scene bg medbay at bg_cinematic with slow_fade
    call screen kinetic_caption("NIGHT CYCLE // FIVE HOURS INTO BLACKOUT", "SECTOR 02 — MEDBAY INFIRMARY", style_mode="tactical", accent="#4CE8D0", auto_dur=2.1)

    show elena vulnerable at stage_center, focus_on

    thought "Medbay is dim and quiet. Dr. Elena Vance stands over glowing medical charts, tired to the bone."

    elena "If you're hurt, sit down. If Hale sent you with more paperwork to sign, leave it in the trash."
    mc "Neither. I brought two hot coffees Tomas hid in Engineering. Thought someone should check on the doctor."

    show elena warm at pos_center, focus_on
    elena "You're [player_name] Mercer. Tomas told me you didn't even flinch in the Reactor Bay."
    elena "And... thank you. I forgot what real coffee tastes like."

    thought "Her cold fingers brush mine as she takes the cup."

    show elena neutral at pos_center, focus_on
    elena "Come look at this screen. I need eyes that don't belong to Marcus Hale."

    show elena tense at pos_center, focus_on
    elena "Four drill techs came up from the moon three days ago. No virus, clean air—yet all four have severe migraines and identical brain spikes."
    elena "Every time they wake up, they ask the same thing: 'Why is the floor humming?'"

    $ unlock_log("log_medbay_anomaly")

    ## MINI-GAME 3: Medbay Neural Anomaly Scanner
    mc "Let me filter the background static on these scans. There's a hidden pattern underneath."
    play music "audio/bgm/bgm_subdeck_anomaly.mp3" fadeout 0.6 fadein 0.6
    window hide
    call screen mg_neural_scan
    if _return == "solved":
        $ mg_neural_solved = True
        $ adjust_affinity("elena", 2)
        $ unlock_log("log_specimen_harmonic")
        scene bg medbay_lockdown_1 at cam_snap_in, vfx_resonance_pulse with cut_cyan_shock
        call screen kinetic_caption("7.42 Hz SIGNAL LOCKED // ORIGIN: SUB-DECK 0", "FOUR BRAINS SYNCED TO ONE SOURCE", style_mode="alert", accent="#4CE8D0", auto_dur=2.2)
        scene bg medbay at bg_cinematic with shot_dissolve
        show elena vulnerable at stage_center, focus_on
        elena "Seven point four-two Hertz—coming right from Sub-Deck 0 below us. No machine makes a signal like that."
    else:
        $ unlock_log("log_specimen_harmonic")
        show elena vulnerable at pos_center, focus_on
        elena "Seven point four-two Hertz, straight from Sub-Deck 0. No normal gear makes a pulse like that."

    mc "And what did Hale do about it?"

    show elena vulnerable at pos_center, focus_on
    elena "He locked their cargo crate down in Sub-Deck 0 and told me to hand out sleeping pills. Twelve hours later, Earth comms died."
    elena "I can fix broken bones, [player_name]. I don't know how to fight whatever he hid under our feet."

    menu:
        "Elena looks close to breaking down. How do you respond?"

        "{color=#4CE8D0}COMFORT HER  //{/color}  Put your hand over hers. \"You're not alone in this anymore, Elena.\"":
            $ adjust_affinity("elena", 2)
            $ flag_elena_confided = True
            $ adjust_morale(3)
            show screen cinematic_letterbox
            play music "audio/bgm/bgm_romance_elena.mp3" fadeout 0.9 fadein 1.1
            scene cg elena_hand_hold at cam_romance_drift, vfx_romance_bloom(0.68, 1.0) with shot_dissolve
            thought "I place my hand gently over hers. She freezes for a second, then curls her fingers warmly around mine."
            mc "Look at me. You don't have to carry this whole station alone. Whatever Hale hid down there, we face it together."
            elena "Careful, [player_name]. Talk like that at two in the morning and I might actually start leaning on you."
            hide screen cinematic_letterbox
            scene bg medbay at bg_cinematic with shot_dissolve
            show elena blush at stage_center, focus_on

        "{color=#68D8FF}STAY FOCUSED  //{/color}  \"Send me the scans. I'll match them against the blackout.\"":
            $ adjust_affinity("elena", 1)
            $ flag_elena_confided = True
            mc "Send the scans to my Datapad. If that moon cargo is broadcasting a signal, it explains both your patients and the blackout."
            play music "audio/bgm/bgm_medbay_intimate.mp3" fadeout 0.9 fadein 1.1
            show elena warm at pos_center, focus_on
            elena "Thank god—someone who wants the truth. Sending them now. Just don't go to Sub-Deck 0 alone, okay?"

    ## ------------------------------------------------------------------------
    ## SCENE 6: QUIET CYCLE — FREE-ROAM EXPLORATION & NIGHT 1 PARTNER
    ## ------------------------------------------------------------------------
    $ set_blackout_time(62, 15)

    thought "Elena grabs her coat. 'I have twenty minutes before my next check. Walk up to the Observation Deck with me?'"
    thought "At the same second, a message from Kira hits my wrist: 'Mercer. Mess Hall. Five minutes. Found something in Hale's files.'"

label ep1_quiet_hub:
    ## Playable 2D Free-Roam Hub: Walk decks, Side Quests, Shop, RPG Combat & Hardware Repair!
    call rpg_free_roam_hub(start_deck="medbay", story_btn="CHOOSE NIGHT 1 PARTNER >>", ally_default="elena") from _call_rpg_free_roam_hub_ep1
    play music "audio/bgm/bgm_station_calm.mp3" fadeout 0.8 fadein 0.8 if_changed
    scene bg corridor_dim at bg_cinematic with shot_dissolve
    window hide
    menu:
        "Twenty minutes before shift change. Who do you meet?"

        "{color=#4CE8D0}DR. ELENA VANCE  //{/color}  Walk up to the Observation Deck with Elena":
            $ flag_ep1_night_route = "elena"
            jump ep1_route_elena

        "{color=#FF7B6B}KIRA SOLIS  //{/color}  Meet Kira in the empty Mess Hall":
            $ flag_ep1_night_route = "kira"
            jump ep1_route_kira

        "{color=#7EB8E6}STAY SOLO  //{/color}  Stay professional and check the logs alone":
            $ flag_ep1_night_route = "solo"
            jump ep1_route_solo


## Optional Non-Linear Exploration Vignettes (Kept for Save Compatibility)
label ep1_bonus_quarters:
    $ set_location("CREW QUARTERS // BERTH 04-A")
    scene bg mc_quarters at bg_cinematic with shot_dissolve
    thought "I unlock my hidden travel drive. Oversight heard rumors months ago that Helios dug something strange out of the moon."
    $ unlock_log("log_oversight_cipher")
    $ adjust_morale(2)
    return

label ep1_bonus_docking:
    $ set_location("SHUTTLE DOCKING BAY // DECK 04")
    scene bg docking_bay at bg_cinematic with shot_dissolve
    play sound "audio/sfx/airlock_hiss.wav"
    thought "Four tons of heavy cryo-armor were unloaded straight to Sub-Deck 0 under armed guard. Nobody uses that much armor for ice samples."
    $ unlock_log("log_shuttle_manifest")
    $ adjust_affinity("hale", 1)
    return

label ep1_bonus_reactor:
    $ set_location("REACTOR & O2 SCRUBBER BAY // DECK 03")
    show screen vfx_reactor_sparks
    scene bg reactor_bay at bg_cinematic with shot_dissolve
    show tomas warm at stage_center, focus_on
    tomas "Back already, [player_name]? Someone is draining huge power straight into Sub-Deck 0. I also sneaked us three percent extra air."
    $ adjust_affinity("tomas", 1)
    $ adjust_o2(3)
    hide tomas with quick_dissolve
    hide screen vfx_reactor_sparks
    return


## ============================================================================
## EPISODE 1 SPOTLIGHT A — DR. ELENA VANCE (OBSERVATION DECK)
## ============================================================================
label ep1_route_elena:
    $ set_location("OBSERVATION DECK // LOW-POWER CYCLE")
    $ adjust_affinity("elena", 2)

    play music "audio/bgm/bgm_romance_elena.mp3" fadeout 1.0 fadein 1.3
    scene bg observation_deck at bg_cinematic with slow_fade
    show elena warm at stage_closeup, focus_on

    thought "Warm gold light from the planet outside washes across Elena's face as she leans against the glass."

    elena "My first month here, I came up every night just to remember Earth was still out there."
    show elena vulnerable at pos_closeup, focus_on
    mc "Are you scared, Elena?"
    elena "Yeah. Not of dying—I'm scared of watching good people lose their minds if the air runs out."
    show elena blush at pos_closeup, focus_on
    elena "Then you walk off a shuttle bringing me stolen coffee and acting like we can actually survive this."

    menu:
        "The glass hums softly beside you."

        "Tuck a loose strand of hair behind her ear.":
            $ adjust_affinity("elena", 2)
            $ flag_ep1_elena_intimate = True
            window hide
            show screen cinematic_letterbox
            show screen vfx_orbital_dust
            scene cg elena_viewport_romance at cam_romance_drift, vfx_romance_bloom(0.72, 1.0) with shot_dissolve
            call screen kinetic_caption("Outside the glass, golden storms spin in silence. Inside, for one quiet moment, nobody is afraid.", "OBSERVATION DECK // NIGHT CYCLE", style_mode="intimate", accent="#F4C87A")
            thought "I reach up slowly. She doesn't pull away—her eyes slip half-shut as my fingers brush her cheek."
            elena "[player_name]..."
            mc "We're getting everyone through these seventy-two hours, Elena. Including you."
            thought "She exhales softly and rests her forehead against mine for one quiet second."
            hide screen cinematic_letterbox

        "Stand shoulder-to-shoulder and watch the planet together.":
            $ adjust_affinity("elena", 1)
            show elena warm at pos_closeup, focus_on
            mc "I'm not leaving until everyone here is safe."
            elena "Good. I don't want to ride this blackout out alone."

    jump ep1_cliffhanger


## ============================================================================
## EPISODE 1 SPOTLIGHT B — KIRA SOLIS (CREW MESS HALL)
## ============================================================================
label ep1_route_kira:
    $ set_location("CREW MESS COMMONS // DECK 03")
    $ adjust_affinity("kira", 2)

    stop music fadeout 0.9
    play music "audio/bgm/bgm_romance_kira.mp3" fadein 1.2
    scene bg mess_hall at bg_cinematic with slow_fade
    show kira neutral at stage_closeup, focus_on

    kira "You actually showed. Thought you'd stay in Medbay with the doctor."
    mc "When the security chief wants to talk off the record, I listen."

    show kira tense at pos_closeup, focus_on
    $ unlock_log("log_kira_directive")

    kira "Secret order 09-BLACK. Hale told me to keep you off the top deck until a company warship arrives in seventy-two hours."
    mc "Seventy-two hours. Exact same time as our 'solar storm' blackout."

    show kira vulnerable at pos_closeup, focus_on
    kira "He never told me the air would fail. I didn't sign up to trap eighty-four civilians just to guard his secret prize."

    show kira blush at pos_closeup, focus_on
    thought "She steps around the table, stopping inches away. All her tough armor drops."

    kira "If I leak this file, Helios throws me in prison. So look at me, [player_name]—can I actually trust you?"

    menu:
        "Kira is closer than she's let anyone get."

        "Meet her eyes. \"Stand with me, Kira. I won't let you take the fall alone.\"":
            $ adjust_affinity("kira", 2)
            $ flag_kira_respected = True
            $ flag_ep1_kira_intimate = True
            window hide
            show screen cinematic_letterbox
            show screen vfx_orbital_dust
            scene cg kira_messhall_romance at cam_romance_drift, vfx_romance_bloom(0.62, 0.0) with shot_dissolve
            call screen kinetic_caption("Her fingers catch my collar, pulling me an inch closer—armor finally gone.", "DECK 03 // OFF THE RECORD", style_mode="intimate", accent="#FF7B6B")
            mc "I work for the people breathing this air, not Hale. Cross this line with me, and I've got your back all the way."
            kira "Damn you, Mercer. Do you know how dangerous it is when I start trusting someone?"
            mc "Then I'll make sure I earn it."
            kira "You'd better. Because now you're stuck with me."
            hide screen cinematic_letterbox

        "Offer your hand. \"We're partners, Chief. Let's open Sub-Deck 0.\"":
            $ adjust_affinity("kira", 1)
            $ flag_kira_respected = True
            mc "No lies, no games. Together we keep this crew alive and expose Sub-Deck 0."
            show kira warm at pos_closeup, focus_on
            kira "Deal, Mediator. God help Marcus Hale."

    jump ep1_cliffhanger


## ============================================================================
## EPISODE 1 SPOTLIGHT C — SOLO DIAGNOSTIC ROUTE
## ============================================================================
label ep1_route_solo:
    $ set_location("CREW QUARTERS // NIGHT DIAGNOSTICS")
    $ adjust_morale(2)
    $ adjust_affinity("tomas", 1)

    play music "audio/bgm/bgm_station_calm.mp3" fadeout 0.9 fadein 1.2
    scene bg mc_quarters at bg_cinematic with slow_fade

    window hide
    call screen kinetic_caption("Keep a clear head. No distractions—just the truth keeping eighty-four people alive.", "BERTH 04-A // SOLO AUDIT", style_mode="tactical", accent="#68D8FF")

    thought "I decline both invites and lock my room. Plugging my hardware key into the terminal pulls up Hale's deleted orders."

    $ unlock_log("log_kira_directive")
    $ unlock_log("log_oversight_cipher")

    thought "Order 09-BLACK: lock down Sub-Deck 0 until a Helios warship arrives in seventy-two hours. Tomas pings me too—he's ready to help tomorrow."

    jump ep1_cliffhanger


## ============================================================================
## SCENE 7: CLIFFHANGER — THE SIGNAL FROM SUB-DECK 0
## ============================================================================
label ep1_cliffhanger:
    $ set_blackout_time(58, 5)
    $ alert_mode = True
    $ set_deck_status("exec", "CRITICAL")

    stop music fadeout 0.35
    play sound "audio/sfx/comms_static.wav"
    show screen vfx_alert_sweep
    show screen cinematic_letterbox
    scene cg subdeck_signal_shock at cam_shockwave_impact, vfx_resonance_pulse with cut_crimson
    play music "audio/bgm/bgm_subdeck_anomaly.mp3" fadein 0.7

    window hide
    call screen kinetic_caption("IT ISN'T A ROCK. IT'S LISTENING TO US.", "LIVE SIGNAL // SUB-DECK 0 — CARGO VAULT C", style_mode="alert")

    play sound "audio/sfx/datapad_ping.wav"
    $ unlock_log("log_subdeck_ping")

    aria "Warning: illegal radio signal detected. Source: Sub-Deck 0, Cargo Vault C."

    comms "« ...IF ANYONE HEARS THIS—STOP HALE FROM TURNING ON THE RING! »"
    comms "« IT'S NOT A MINERAL! IT'S LISTENING TO US! CHECK THE MESS HALL LOCKERS BEFORE THE AIR— »"

    play sound "audio/sfx/comms_static.wav"
    with shake_heavy

    thought "The voice cuts to harsh static—leaving a deep, cold hum shaking right through the floor under our boots."

    hide screen cinematic_letterbox
    if flag_ep1_night_route == "elena":
        scene bg observation_alert at cam_handheld_alert with shot_dissolve
        show elena tense at stage_center, focus_on
        elena "[player_name]... feel the floor vibrating? That's the exact hum my patients heard."
        mc "Someone's still alive down in Sub-Deck 0—and Hale just cut them off."
        elena "Then we don't have three days. We barely have tonight."
    elif flag_ep1_night_route == "kira":
        scene bg mess_hall at cam_handheld_alert with shot_dissolve
        show kira tense at stage_center, focus_on
        kira "Cargo Vault C is supposed to be empty! Who did Hale lock down there?!"
        mc "Whoever tried to warn us. And whatever they pulled from the moon is waking up."
        kira "Gear up, Mercer. At sunrise, we break into Sub-Deck 0."
    else:
        scene bg corridor_alert at cam_handheld_alert with shot_dissolve
        show tomas tense at stage_center, focus_on
        tomas "[player_name]! Someone's trapped down in Cargo Vault C!"
        mc "Hale faked the blackout and locked one of his own crew underground. Rest up, Tomas—tomorrow we crack that vault open."
        tomas "Count me in, Mediator."

    hide screen vfx_orbital_dust
    hide screen vfx_alert_sweep
    hide screen vfx_reactor_sparks
    window hide
    stop music fadeout 1.8
    scene black with slow_fade
    pause 0.5

    $ hud_visible = False
    $ alert_mode = False
    $ persistent.ep1_completed = True

    ## Display Interactive Episode 1 Completion & Stats Debrief
    call screen episode_summary_card
    if _return == "ep2":
        jump ep2_start
    return
