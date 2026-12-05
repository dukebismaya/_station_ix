## ============================================================================
## STATION IX — EPISODE 02: THIN AIR (Hours 58 -> 34)
## Crisp Plain-English Dialogue, True Choice Branching,
## 6 Full-Motion 1080p WebM Cutscenes, 7 Mature CGs & Dr. Priya Nair Extraction
## ============================================================================

label ep2_start:
    $ current_episode = 2
    $ hud_visible = False
    $ alert_mode = False

    ## Preserve earned Episode 1 O2 advantage
    if not blackout_active:
        $ set_blackout_time(56, 40)
        $ station_o2 = 66
        $ crew_morale = 58
    else:
        $ set_blackout_time(56, 40)
        if flag_scrubber_fast_patch:
            $ station_o2 = max(72, min(station_o2 - 12, 76))
        else:
            $ station_o2 = max(62, min(station_o2 - 16, 67))

    ## Non-Skippable Cinematic Episode 2 Title Card
    window hide
    stop music fadeout 1.0
    scene black
    show screen episode_title_card("EPISODE 02", "THIN AIR", "ORBITAL RELAY STATION IX // LOW OXYGEN ALERT")
    call screen cutscene_lock(4.1)
    hide screen episode_title_card

    ## If launched directly into Episode 2 from Main Menu, let player pick Night 1 path
    if flag_ep1_night_route == "":
        scene bg observation_alert_alt at bg_cinematic with slow_fade
        menu:
            "PREVIOUSLY ON STATION IX // Who did you get closest to last night?"

            "{color=#4CE8D0}DR. ELENA VANCE  //{/color}  Stayed with Elena on the Observation Deck (Saved Reactor Proof)":
                $ flag_ep1_night_route = "elena"
                $ flag_ep1_elena_intimate = True
                $ flag_scrubber_evidence = True
                $ flag_found_relay_override = True
                $ flag_elena_confided = True
                $ elena_affinity = 5
                $ kira_affinity = 2
                $ tomas_trust = 2
                $ station_o2 = 66

            "{color=#FF7B6B}KIRA SOLIS  //{/color}  Made a secret deal with Kira in the Mess Hall (Saved Reactor Proof)":
                $ flag_ep1_night_route = "kira"
                $ flag_ep1_kira_intimate = True
                $ flag_scrubber_evidence = True
                $ flag_found_relay_override = True
                $ flag_kira_respected = True
                $ kira_affinity = 5
                $ elena_affinity = 2
                $ tomas_trust = 2
                $ station_o2 = 66

            "{color=#7EB8E6}STAYED SOLO  //{/color}  Kept things strictly professional (Welded Stack 3B for Extra Air)":
                $ flag_ep1_night_route = "solo"
                $ flag_scrubber_fast_patch = True
                $ flag_found_relay_override = True
                $ tomas_trust = 3
                $ elena_affinity = 2
                $ kira_affinity = 2
                $ station_o2 = 74

    ## ------------------------------------------------------------------------
    ## SCENE 1: RATIONING MORNING — YELLOW ALERT
    ## ------------------------------------------------------------------------
    $ set_location("CREW QUARTERS // BERTH 04-A")
    $ hud_visible = True
    $ set_deck_status("obs", "DEGRADED")
    $ set_deck_status("corridor", "STRAINED")
    $ set_deck_status("mess", "ALERT")
    $ set_deck_status("medbay", "STRAINED")
    $ set_deck_status("exec", "LOCKDOWN")

    play music "audio/bgm/bgm_station_calm.mp3" fadein 1.6
    show screen vfx_orbital_dust
    scene bg mc_quarters at bg_cinematic, vfx_cinematic_grade(0.28, 0.14, 0.0) with slow_fade

    window hide
    if flag_scrubber_fast_patch:
        call screen kinetic_caption("Welding Stack 3B bought us 74% oxygen—enough to stay sharp, barely enough to stop a panic.", "DECK 02 // MORNING SHIFT — T-56:40", style_mode="tactical", accent="#00E5C3")
    else:
        call screen kinetic_caption("66% oxygen won't kill you yet—it just gives everyone headaches and short tempers.", "DECK 02 // AIR RATIONING — T-56:40", style_mode="tactical", accent="#FFB020")

    play sound "audio/sfx/airlock_hiss.wav"
    pause 0.25

    if flag_ep1_night_route == "kira":
        show kira tense at stage_center, focus_on
        kira "Grab your jacket, Mercer. Big trouble on Deck 3."
        mc "Good morning to you too. What happened?"
        kira "Someone leaked that Hale's top floor has its own private air supply. Half the crew just blocked off the Mess Hall—and Tomas is trapped inside!"
        if flag_ep1_kira_intimate:
            show kira warm at pos_center, focus_on
            kira "And after last night, don't think I'm letting you walk into a riot alone."
        else:
            show kira neutral at pos_center, focus_on
            kira "Stay close to me down there. They're angry and looking for a target."
    elif flag_ep1_night_route == "elena":
        show elena determined at stage_center, focus_on
        elena "[player_name]—thank god you're up! We have two emergencies at once."
        mc "Slow down, Elena. Tell me."
        elena "The floor hum spiked again—two of my patients woke up speaking the exact same words together. And now the crew found out Hale is hoarding clean air upstairs!"
        if flag_ep1_elena_intimate:
            show elena vulnerable at pos_center, focus_on
            elena "Kira's cornered in the Mess Hall. Promise me you won't get yourself hurt down there."
        else:
            show elena tense at pos_center, focus_on
            elena "An angry mob trapped Kira in the Mess Hall. If someone throws a punch, the whole station explodes."
    else:
        show tomas tense at stage_center, focus_on
        tomas "Wake up, Mediator! Deck 3 just boiled over!"
        mc "What set them off, Tomas?"
        tomas "Crew found out Hale is breathing fresh luxury air while the lower decks ration oxygen! Twelve guys just cornered Kira's guards in the Mess Hall!"
        if flag_scrubber_fast_patch:
            show tomas neutral at pos_center, focus_on
            tomas "Your fast weld kept the air high enough to stall them, but we need you down there now!"

    hide kira with quick_dissolve
    hide elena with quick_dissolve
    hide tomas with quick_dissolve
    hide screen vfx_orbital_dust

    $ set_location("CENTRAL SPINE CORRIDOR // LOW AIR ALERT")
    play music "audio/bgm/bgm_tension_corporate.mp3" fadeout 0.8 fadein 0.8
    scene bg corridor_dim at cam_push_in(12.0, 1.08), vfx_cinematic_grade(0.32, 0.12, 0.0) with shot_dissolve

    thought "Down the ramp toward Deck 3, steel crashes against steel—and somebody screams."

    ## ------------------------------------------------------------------------
    ## SCENE 2: MESS HALL RATIONING RIOT — ACTION & RPG BOSS FIGHT
    ## ------------------------------------------------------------------------
    $ set_location("CREW MESS COMMONS // DECK 03")
    $ set_blackout_time(54, 20)
    $ alert_mode = True
    $ set_deck_status("mess", "CRITICAL")

    stop music fadeout 0.3
    play sound "audio/sfx/hull_shudder.wav"
    play music "audio/bgm/bgm_panic_blackout.mp3" fadein 0.6
    scene bg mess_hall at cam_handheld_alert with shot_dissolve

    thought "I throw the door open into pure chaos—twelve angry workers swinging heavy wrenches straight at Kira!"

    ## Non-Skippable WebM Cutscene!
    window hide
    show screen vfx_alert_sweep
    show screen vfx_reactor_sparks
    show screen cinematic_letterbox
    play sound "audio/sfx/comms_static.wav"
    scene vid ep2_riot_brawl with cut_crimson
    call screen cutscene_lock(3.92)
    scene cg ep2_mess_riot_brawl at cam_dutch_tension, vfx_action_grit(0.84) with beat_dissolve
    call screen kinetic_caption("DECK 03 MESS HALL // FULL RIOT", "TWELVE DECKHANDS ARMED — DEFEND THE AIR CONTROLS", style_mode="alert")

    thought "Flying glass cuts Kira's cheek—she doesn't even blink. Right beside me, a panicked worker lunges at my head with a steel crowbar!"

    $ _riot_assist = 0.0
label ep2_riot_reflex_check:
    window hide
    call screen mg_riot_reflex(extra_time=_riot_assist)
    if _return == "failed":
        ## DYNAMIC REALISTIC TRAUMA DEATH / MISSION TERMINATED SEQUENCE
        stop music fadeout 0.1
        hide screen cinematic_letterbox
        play sound "audio/sfx/death_tinnitus.wav"
        scene cg ep2_mess_riot_brawl at cam_dutch_tension, vfx_action_grit(1.0) with cut_crimson
        with shake_heavy
        window hide
        call screen kinetic_caption("DIRECT HIT // SEVERE HEAD INJURY", "DECK 03 MESS HALL — VITALS FAILING", style_mode="alert", min_wait=0.85)
        kira "Mercer! MERCER—GET UP! SOMEBODY CALL ELENA RIGHT NOW!"
        scene black with Fade(0.45, 0.25, 0.45, color="#2C040A")
        call screen mission_failed(
            cause_code="BLUNT FORCE TRAUMA // DECK 03 RIOT",
            headline="MEDIATOR DOWN",
            detail="The crowbar hit before you could block it. In the panic, the crowd smashed Deck 3's oxygen pipes.",
            allow_assist_retry=True
        )
        if _return == "retry_assist":
            $ _riot_assist = 5.0
        play music "audio/bgm/bgm_panic_blackout.mp3" fadein 0.5
        show screen cinematic_letterbox
        scene cg ep2_mess_riot_brawl at cam_dutch_tension, vfx_action_grit(0.84) with shot_dissolve
        jump ep2_riot_reflex_check

    thought "I block the crowbar and shove him back—then a huge worker in an armored exosuit charges straight through the tables!"

label ep2_riot_boss_fight:
    window hide
    hide screen cinematic_letterbox
    call screen rpg_combat_screen("riot_enforcer", "kira")
    if _return == "defeat":
        stop music fadeout 0.1
        play sound "audio/sfx/death_tinnitus.wav"
        scene black with Fade(0.4, 0.2, 0.4, color="#2C040A")
        call screen mission_failed(
            cause_code="COMBAT TRAUMA // DECK 03 RIOT",
            headline="OVERWHELMED IN MESS HALL",
            detail="The exosuit brawler broke your guard. Use EMP Breaker to stun his Heavy Swing, or Guard to block and counter!",
            allow_assist_retry=False
        )
        play music "audio/bgm/bgm_panic_blackout.mp3" fadein 0.5
        jump ep2_riot_boss_fight

    show screen cinematic_letterbox
    scene cg ep2_mess_riot_brawl at cam_dutch_tension, vfx_action_grit(0.75) with shot_dissolve
    thought "Kira's baton cracks across his armor—the giant brawler drops hard, silencing the whole room!"

    tomas "Stop it, damn it! Smash those air valves and we all die before lunch!"
    kira "Drop the weapons—NOW!"

    hide screen cinematic_letterbox
    scene bg mess_hall_riot at cam_dutch_tension, vfx_action_grit(0.45) with shot_dissolve
    show kira aiming at stage_right, focus_on
    show tomas wrench at stage_left, focus_off

    thought "The crowd freezes, breathing hard. Every single eye locks onto me."

    menu:
        "One wrong word and the fight starts again. How do you end it?"

        "{color=#00E5C3}SHOW THE PROOF  //{/color}  Flash Hale's blackout code & sabotage evidence to the crowd." if flag_scrubber_evidence or flag_found_relay_override:
            $ flag_ep2_riot_outcome = "truth"
            $ adjust_morale(7)
            $ adjust_affinity("tomas", 2)
            $ adjust_affinity("kira", 1)
            mc "Put the pipes down! Kira didn't cut our Earth signal—Marcus Hale did! I have his ID code right here!"
            show tomas wrench at pos_left, focus_on
            show kira aiming at pos_right, focus_off
            if flag_scrubber_evidence:
                tomas "He's right! We pulled a sabotage chip out of Stack 3B ourselves! Save your anger for Hale upstairs—not each other!"
            else:
                tomas "He's right! Hale locked the top floor the second comms died. Stop fighting the people keeping you alive!"
            thought "One by one, the tools drop to the floor. The riot is over."

        "{color=#FF7B6B}BACK KIRA UP  //{/color}  Stand with Kira and order the room locked down.":
            $ flag_ep2_riot_outcome = "authority"
            $ adjust_affinity("kira", 2)
            $ adjust_morale(3)
            mc "Enough! Touch one more officer and I lock this deck down under official arrest orders—every single one of you loses your pay and license!"
            show kira warm at pos_right, focus_on
            kira "You heard the Mediator. Back to your rooms. Medbay's open if you're hurt. Move!"
            thought "Nobody tests her baton again. The crowd clears out fast."

        "{color=#7EB8E6}PUT THEM TO WORK  //{/color}  Share live air readings and sign volunteers onto repair duty.":
            $ flag_ep2_riot_outcome = "solidarity"
            $ adjust_affinity("tomas", 2)
            $ adjust_o2(3)
            $ adjust_morale(5)
            mc "No more secrets! Tomas is putting live air numbers on every deck screen—and anyone who can weld, grab a kit and help us protect the tanks!"
            show tomas warm at pos_left, focus_on
            tomas "Now that's a leader! Come on, grab a sealant kit and help save your own air!"
            thought "Giving scared people a real job calms them down faster than threats. Within two minutes the room empties."

    $ unlock_log("log_ep2_ration_riot")
    $ alert_mode = False
    hide screen vfx_alert_sweep
    hide screen vfx_reactor_sparks

    show kira tense at pos_right, focus_on
    show tomas neutral at pos_left, focus_off
    mc "You're bleeding, Kira."
    kira "Just a scratch. Remember that message from Sub-Deck 0 last night? Check the Mess Hall vent lockers."
    show tomas neutral at pos_left, focus_on
    show kira tense at pos_right, focus_off
    tomas "Locker 4B is right behind the kitchen. I'll guard the door—go!"

    hide tomas with quick_dissolve
    hide kira with quick_dissolve

    ## ------------------------------------------------------------------------
    ## SCENE 3: THE VENTILATION LOCKER CLUE — BLOOD IN THE DUCT
    ## ------------------------------------------------------------------------
    $ set_location("MESS HALL VENT ALCOVE // DECK 03")
    $ set_blackout_time(51, 10)
    play music "audio/bgm/bgm_subdeck_anomaly.mp3" fadeout 1.0 fadein 1.2
    show screen vfx_cryo_mist
    scene bg vent_shaft at cam_push_in(12.0, 1.08), vfx_cinematic_grade(0.36, 0.14, 0.0) with med_dissolve

    thought "Ice-cold air leaks out of Locker 4B. I pry the grate open and shine my light inside."

    window hide
    show screen cinematic_letterbox
    scene cg ep2_locker_blood_clue at cam_push_in(10.0, 1.09), vfx_cryo_flashlight(1.0) with shot_dissolve
    call screen kinetic_caption("Dried blood across a frozen pipe—and a hidden keycard plus voice chip taped underneath.", "LOCKER 4B // HIDDEN CLUE", style_mode="cinematic", accent="#68D8FF")

    $ unlock_log("log_ep2_priya_chip")
    play sound "audio/sfx/comms_static.wav"

    priya "« ...Dr. Priya Nair. Hale locked me inside Cargo Vault C because I refused to push the power ring past forty megawatts. »"
    priya "« That crystal isn't a dead rock. It reads human brainwaves and talks back. Don't let him wake it up— »"

    hide screen cinematic_letterbox
    scene bg vent_shaft at bg_cinematic with shot_dissolve
    show kira tense at stage_center, focus_on

    kira "Hale told everyone Priya was still down on the moon. He faked the crew list."
    mc "She's alive down in Sub-Deck 0. And this keycard gets us to the lift—once we hack his lock."
    kira "Wait—my wrist alert just tripped. Elena hit the Medbay emergency alarm!"

    hide kira with quick_dissolve
    hide screen vfx_cryo_mist

    ## ------------------------------------------------------------------------
    ## SCENE 4: MEDBAY QUARANTINE CRISIS & BIOMETRIC OVERRIDE
    ## ------------------------------------------------------------------------
    $ set_location("MEDBAY QUARANTINE WARD // SECTOR 02")
    $ set_blackout_time(46, 10)
    play sound "audio/sfx/airlock_hiss.wav"
    play music "audio/bgm/bgm_tension_corporate.mp3" fadeout 0.7 fadein 0.7
    scene bg medbay_lockdown_1 at cam_handheld_alert, vfx_cinematic_grade(0.30, 0.16, 0.0) with med_dissolve

    show elena determined at stage_center, focus_on
    elena "Thank god you're here! Stay behind the yellow line—watch the beds!"

    ## Mid-scene dynamic alternate background shift + Specimen Zero GLSL resonance wave!
    play sound "audio/sfx/scan_anomaly.wav"
    scene bg medbay_lockdown_2 at cam_handheld_alert, vfx_resonance_pulse with cut_cyan_shock
    show elena determined at stage_center, focus_on

    thought "A freezing wave ripples up through the floor. Behind the glass, all four patients sit straight up at once—speaking together in one creepy voice:"
    comms "« The ice is open. Open the ring. »"

    $ unlock_log("log_ep2_quarantine_sync")

    elena "Every time Hale turns up the power downstairs, their brains lock onto it! Full power will kill all four of them!"
    mc "We found Priya's keycard. Let me bypass Hale's elevator lock from this medical terminal without setting off his alarms."

    ## MINI-GAME 5: Sub-Deck 0 Biometric Circuit Override
    play music "audio/bgm/bgm_minigame_focus.mp3" fadeout 0.5 fadein 0.5
    window hide
    call screen mg_vault_hack
    if _return == "solved":
        $ mg_hack_solved = True
        $ adjust_affinity("elena", 1)
        $ adjust_affinity("kira", 1)
        elena "You actually cracked a top-security lock from a medical screen... remind me never to play cards against you."
    else:
        thought "The auto-bypass cuts Hale's lift lock clean open."

    $ set_deck_status("exec", "OVERRIDE READY")
    hide elena with quick_dissolve

    ## Optional Free-Roam Preparation Phase before descending to Sub-Deck 0!
    menu:
        "Tomas needs ten minutes to power the lift. Explore Station IX or head straight to the breach?"

        "{color=#00E5C3}EXPLORE STATION (FREE-ROAM RPG)  //{/color}  Walk decks, buy gear, finish Side Quests & gift crew":
            call rpg_free_roam_hub(start_deck="corridor", story_btn="PROCEED TO PRE-BREACH >>", ally_default="kira") from _call_rpg_free_roam_hub_ep2

        "{color=#68D8FF}CONTINUE STORY  //{/color}  Go straight to the pre-breach scene":
            pass

    ## ------------------------------------------------------------------------
    ## SCENE 5: QUIET BEFORE THE BREACH — TRUE CHOICE-DRIVEN EXCLUSIVITY
    ## ------------------------------------------------------------------------
    $ set_blackout_time(41, 30)
    play music "audio/bgm/bgm_medbay_intimate.mp3" fadeout 1.0 fadein 1.2
    scene bg corridor_dim at bg_cinematic with slow_fade

    thought "Ten minutes until Tomas powers the lift to Sub-Deck 0—and we walk straight into Marcus Hale."

    ## ROUTE A: Committed to Elena on Night 1
    if flag_ep1_night_route == "elena":
        play sound "audio/sfx/datapad_ping.wav"
        kira "« Lift hallway is clear, Mercer. Ten minutes till power's up. Go see Elena before we drop—I've got watch. »"
        jump ep2_romance_elena

    ## ROUTE B: Committed to Kira on Night 1
    elif flag_ep1_night_route == "kira":
        play sound "audio/sfx/datapad_ping.wav"
        elena "« My patients are stable for now, [player_name]. Kira slipped down the Deck 2 alcove with that cut on her cheek—go check on her before you head down. »"
        jump ep2_romance_kira

    ## ROUTE C: Stayed Solo on Night 1
    else:
        menu:
            "Ten quiet minutes before the breach. Who do you meet?"

            "{color=#7EB8E6}STAY MISSION-FOCUSED  //{/color}  Meet Tomas to grab a custom EMP gadget for Hale's gun.":
                jump ep2_solo_prep

            "{color=#4CE8D0}DR. ELENA VANCE  //{/color}  Go back into Medbay to see Elena." if elena_affinity >= 2:
                jump ep2_romance_elena

            "{color=#FF7B6B}KIRA SOLIS  //{/color}  Find Kira in the quiet hallway alcove." if kira_affinity >= 2 and not flag_kira_defied:
                jump ep2_romance_kira


## ============================================================================
## EPISODE 2 PATH C — TACTICAL PREP WITH TOMAS
## ============================================================================
label ep2_solo_prep:
    $ set_location("SUB-DECK LIFT JUNCTION // DECK 02")
    $ flag_ep2_solo_prep = True
    $ adjust_affinity("tomas", 2)
    $ adjust_o2(3)
    $ adjust_morale(4)

    play music "audio/bgm/bgm_tension_corporate.mp3" fadeout 0.7 fadein 0.9
    scene bg corridor_dim at bg_cinematic with shot_dissolve
    show tomas warm at stage_center, focus_on

    tomas "Knew you'd come here instead of hiding, Mediator. Catch!"
    thought "Tomas tosses me a palm-sized EMP pulse device wrapped in orange tape."
    mc "Tell me this won't blow my hand off."
    tomas "One-shot micro-EMP! Fries any smart-pistol or door lock in ten feet. I also boosted station air by three percent. Bring Priya back alive!"
    hide tomas with quick_dissolve
    jump ep2_subdeck_breach


## ============================================================================
## EPISODE 2 ROMANCE A — DR. ELENA VANCE (MEDBAY SANCTUARY)
## ============================================================================
label ep2_romance_elena:
    $ set_location("MEDBAY SANCTUARY // SECTOR 02")
    $ adjust_affinity("elena", 2)

    play music "audio/bgm/bgm_romance_elena.mp3" fadeout 0.9 fadein 1.2
    show screen vfx_orbital_dust
    scene bg medbay at cam_romance_drift, vfx_romance_bloom(0.45, 0.90) with slow_fade
    show elena coat_off at stage_closeup, focus_on

    elena "You didn't have to come back here, [player_name]. You're about to go down that lift."
    mc "That's exactly why I came back."

    thought "She steps right up to me, fingers resting lightly against my chest."

    if flag_ep1_elena_intimate:
        elena "Since last night by the glass, I can't stop thinking about how safe everything felt with you there."
    else:
        elena "I told myself for two years never to fall for anyone out here. Too far from Earth."

    show elena blush at pos_closeup, focus_on
    elena "Then you walk in, save this whole crew, and actually see me."

    menu:
        "Her breath is warm, barely inches away."

        "{color=#4CE8D0}KISS HER  //{/color}  Hold the back of her neck and pull her into a passionate kiss.":
            $ flag_ep2_kiss_elena = True
            $ adjust_affinity("elena", 3)
            window hide
            show screen cinematic_letterbox
            scene vid ep2_elena_kiss with beat_dissolve
            call screen cutscene_lock(9.90)
            scene cg ep2_elena_kiss at cam_romance_drift, vfx_romance_bloom(0.72, 1.0) with beat_dissolve
            call screen kinetic_caption("Two days of fear and thin air finally breaking loose all at once.", "MEDBAY SANCTUARY // SECTOR 02", style_mode="intimate", accent="#F4C87A")
            thought "She meets me halfway with a soft gasp, fingers gripping my jacket tight as the warm lamp glows around us."
            elena "[player_name]... don't you dare get killed down there. Promise me."
            mc "I'm coming right back to you, Elena."
            hide screen cinematic_letterbox

        "{color=#68D8FF}HOLD HER CLOSE  //{/color}  Pull her tight into your arms.":
            $ adjust_affinity("elena", 2)
            show elena warm at pos_closeup, focus_on
            mc "Once we shut Hale down, we're getting off this station together."
            elena "Alright. Go save Priya—and come back in one piece."

    hide screen vfx_orbital_dust
    jump ep2_subdeck_breach


## ============================================================================
## EPISODE 2 ROMANCE B — KIRA SOLIS (CORRIDOR ALCOVE)
## ============================================================================
label ep2_romance_kira:
    $ set_location("SHADOWED CORRIDOR ALCOVE // SECTOR 02")
    $ adjust_affinity("kira", 2)

    play music "audio/bgm/bgm_romance_kira.mp3" fadeout 0.9 fadein 1.2
    scene bg corridor_dim at cam_romance_drift, vfx_romance_bloom(0.38, 0.15) with slow_fade
    show kira casual at stage_closeup, focus_on

    kira "Look who survived his first space riot without losing a tooth."
    mc "You're the one who took glass to the face and didn't blink. Let me see it."

    if flag_ep1_kira_intimate:
        kira "First you promise I'm not taking the fall alone. Then you step between twelve pipes to back me up."
    else:
        kira "You jumped into twelve angry guys to watch my back, Mercer. Nobody here has done that in three years."

    show kira blush at pos_closeup, focus_on
    kira "You're making it really hard to stay strictly professional."

    menu:
        "The hallway is empty and quiet."

        "{color=#FF7B6B}KISS HER  //{/color}  Slide your hand to her waist and let her pull you in.":
            $ flag_ep2_kiss_kira = True
            $ adjust_affinity("kira", 3)
            window hide
            show screen cinematic_letterbox
            show screen vfx_orbital_dust
            scene vid ep2_kira_kiss with beat_dissolve
            call screen cutscene_lock(9.90)
            scene cg ep2_kira_kiss at cam_romance_drift, vfx_romance_bloom(0.64, 0.0) with beat_dissolve
            call screen kinetic_caption("No blackout. No Marcus Hale. Just heat, breath, and a line neither of us wants to cross back.", "DECK 02 ALCOVE // OFF THE CLOCK", style_mode="intimate", accent="#FF7B6B")
            thought "Kira grabs my collar and backs me right against the steel wall—kissing me hard enough to steal my breath."
            kira "...Okay. Yeah. Definitely way past professional."
            mc "Not complaining, Chief."
            kira "Save the smile for Hale. Let's go crack his vault."
            hide screen cinematic_letterbox

        "{color=#68D8FF}PROMISE HER  //{/color}  Touch her jaw gently. \"After Sub-Deck 0, we finish this.\"":
            $ adjust_affinity("kira", 2)
            show kira warm at pos_closeup, focus_on
            mc "Stay alive down there, Kira. Once this is over, I owe you a real drink."
            kira "Holding you to that, Mediator. Grab your gear."

    hide screen vfx_orbital_dust
    jump ep2_subdeck_breach


## ============================================================================
## SCENE 6: BREACH INTO SUB-DECK 0 — HALE AT GUNPOINT
## ============================================================================
label ep2_subdeck_breach:
    $ set_location("SUB-DECK 0 // ARMORED VAULT APPROACH")
    $ set_blackout_time(38, 0)
    $ alert_mode = True

    stop music fadeout 0.6
    play sound "audio/sfx/airlock_hiss.wav"
    play music "audio/bgm/bgm_subdeck_anomaly.mp3" fadein 1.0

    ## Non-Skippable Full-Motion Vault Door Breach Cutscene!
    window hide
    show screen cinematic_letterbox
    scene vid ep2_vault_breach with beat_dissolve
    call screen cutscene_lock(7.74)
    hide screen cinematic_letterbox

    show screen vfx_cryo_mist
    scene bg subdeck_corridor at cam_push_in(14.0, 1.09), vfx_cinematic_grade(0.36, 0.20, 0.0) with beat_dissolve

    thought "Freezing mist rolls over our boots as the giant vault doors open. Ahead, glowing blue light leaks from Cargo Vault C—and Marcus Hale is waiting."

    show hale unmasked at stage_center, focus_on
    play sound "audio/sfx/ui_click.wav"
    window hide
    show screen cinematic_letterbox
    scene cg ep2_hale_gunpoint at cam_dutch_tension, vfx_action_grit(0.78) with cut_flash

    hale "That's far enough, [player_name]! Drop the baton, Kira—I won't ask twice!"
    if flag_probed_hale:
        hale "You've been digging into the moon files since you stepped off the shuttle! I should've locked you up on Day One!"
    elif flag_ep2_riot_outcome == "truth":
        hale "Showing my private codes to a room full of angry mechanics—do you know what you ruined?!"

    kira "You're pointing a gun at a government inspector, Marcus. Put it down before you add murder to your crimes."

    $ unlock_log("log_ep2_hale_manifesto")

    hale "Murder?! Look behind me! Unlimited clean energy—stronger than any reactor on Earth! Headquarters wanted to lock it away forever!"
    mc "You trapped Priya Nair in a freezing vault and starved eighty-four people of air just to buy three days!"

    hide screen cinematic_letterbox
    scene bg subdeck_corridor at cam_dutch_tension with shot_dissolve
    show hale unmasked at stage_left, focus_on
    show kira aiming at stage_right, focus_off

    hale "Our warship VANGUARD-IV arrives by morning! Once the ring hits forty-five megawatts, this crystal is mine—back off!"

    menu:
        "Hale's finger tightens on the trigger while he reaches for the Vault switch. Move NOW!"

        "{color=#7EB8E6}FIRE TOMAS'S EMP  //{/color}  Fry Hale's smart-gun dead in his hand!" if flag_ep2_solo_prep:
            $ flag_ep2_hale_choice = "emp"
            $ adjust_morale(5)
            $ adjust_affinity("tomas", 2)
            $ adjust_affinity("kira", 2)
            play sound "audio/sfx/comms_static.wav"
            with cut_flash
            thought "I fire Tomas's EMP! A blue spark snaps across the room—Hale's smart-gun flashes red and locks dead!"
            hale "My gun's fried! Damn you, Mercer!"
            kira "Nice toy! Stay down, Marcus!"
            thought "Snarling, Hale dives backward through the Vault door and slams the power lever to maximum!"

        "{color=#00E5C3}BROADCAST HIS CONFESSION  //{/color}  Play his own words live over every station speaker!" if (not flag_ep2_solo_prep) and (flag_scrubber_evidence or flag_found_relay_override):
            $ flag_ep2_hale_choice = "broadcast"
            $ adjust_morale(8)
            $ adjust_affinity("elena", 1)
            $ adjust_affinity("tomas", 2)
            play sound "audio/sfx/datapad_ping.wav"
            mc "Too late, Marcus! My wrist link has been broadcasting live to every deck since you pulled that gun. The whole crew just heard everything!"
            hale "You—! Fine! Let them watch history!"
            thought "Panicking, Hale backs into the Vault room and slams the power lever all the way up!"

        "{color=#FF7B6B}DISTRACT HIM FOR KIRA  //{/color}  Draw his aim so Kira can strike his gun arm!":
            $ flag_ep2_hale_choice = "flank_kira"
            $ adjust_affinity("kira", 2)
            mc "Then shoot me, Marcus! Let's see you explain an executed inspector to Earth!"
            if flag_ep2_kiss_kira or kira_affinity >= 4:
                thought "Kira moves in perfect sync—the second he aims at me, her stun baton cracks his wrist and sends the gun flying!"
                $ adjust_morale(4)
            else:
                thought "His barrel twitches toward me—giving Kira half a second to knock his arm wide as a wild shot sparks off the ceiling!"
            hale "Get off me!"
            thought "Stumbling back through the hatch, Hale throws his weight onto the power-ramp lever!"

        "{color=#4CE8D0}SHIELD ELENA & OPEN AIR VENT  //{/color}  Pull Elena to cover and blast warm air into Priya's room!":
            $ flag_ep2_hale_choice = "shield_elena"
            $ adjust_affinity("elena", 2)
            $ adjust_o2(4)
            mc "Elena—get down! I'm opening Priya's emergency air vent!"
            thought "I push Elena behind steel cover and slam the air bypass valve, pumping warm oxygen into Priya's frozen chamber."
            if flag_ep2_kiss_elena or elena_affinity >= 4:
                elena "Watch the door, [player_name]!"
            hale "Stay back!"
            thought "Hale lunges into the inner room and shoves the power lever straight into redline!"

    $ flag_ep2_hale_confronted = True
    hide hale with quick_dissolve
    hide kira with quick_dissolve

    ## ------------------------------------------------------------------------
    ## SCENE 7: CLIMAX — SPECIMEN ZERO AWAKENS & DR. PRIYA NAIR RESCUE
    ## ------------------------------------------------------------------------
    $ set_location("SUB-DECK 0 // CARGO VAULT C")
    $ set_blackout_time(34, 40)

    play sound "audio/sfx/hull_shudder.wav"
    play music "audio/bgm/bgm_action_reactor.mp3" fadeout 0.4 fadein 0.6
    scene bg exec_vault_1 at cam_push_in(8.0, 1.08), vfx_resonance_ambient(0.25) with shot_dissolve

    thought "Giant metal rings spin to a screaming whine around a glowing dark crystal."

    aria "WARNING. POWER RING OVER 45 MEGAWATTS. EXPLOSION IMMINENT."

    hale "Come on... lock the phase! Lock it!"

    ## HIGH-STAKES TIMED SURVIVAL MINI-GAME RIGHT BEFORE THE EXPLOSION!
    thought "Power is spiking past redline! Cut all four plasma breakers and drop the blast shield in 15 seconds—or the whole sub-deck blows!"

    $ _phase_assist = 0.0
label ep2_phase_lock_check:
    window hide
    call screen mg_phase_lock_breach(extra_time=_phase_assist)
    if _return == "failed":
        ## DYNAMIC REALISTIC UNCONTAINED CORE DETONATION DEATH SEQUENCE!
        stop music fadeout 0.1
        play sound "audio/sfx/death_core_blast.wav"
        scene cg ep2_specimen_shatter at cam_shockwave_impact, vfx_resonance_pulse with cut_cyan_shock
        with shake_heavy
        window hide
        call screen kinetic_caption("60.0 MW CORE EXPLOSION // SUB-DECK 0 DESTROYED", "HULL BREACH — ALL LIFE SIGNS LOST", style_mode="alert", min_wait=1.0)
        scene black with Fade(0.20, 0.25, 0.55, color="#B8FCFF")
        call screen mission_failed(
            cause_code="CORE EXPLOSION // 60.0 MW OVERLOAD",
            headline="STATION IX LOST",
            detail="Specimen Zero exploded inside Cargo Vault C. The shockwave tore open the lower hull and vented the station into space.",
            allow_assist_retry=True
        )
        if _return == "retry_assist":
            $ _phase_assist = 5.0
        play music "audio/bgm/bgm_action_reactor.mp3" fadein 0.4
        scene bg exec_vault_1 at cam_push_in(8.0, 1.08), vfx_resonance_ambient(0.25) with shot_dissolve
        jump ep2_phase_lock_check

    thought "All four breakers snap loose—I slam the blast shield down half a second before the crystal explodes!"

    ## NON-SKIPPABLE EXPLOSIVE CLIMAX VIDEO CUTSCENE -> GLASS SHATTER CG!
    window hide
    stop music fadeout 0.2
    play sound "audio/sfx/glass_shatter_glitch.wav"
    show screen vfx_alert_sweep
    show screen cinematic_letterbox
    scene vid ep2_specimen_awaken with cut_cyan_shock
    call screen cutscene_lock(13.90)
    play music "audio/bgm/bgm_subdeck_anomaly.mp3" fadein 0.5
    scene cg ep2_specimen_shatter at cam_shockwave_impact, vfx_resonance_pulse with beat_dissolve
    call screen kinetic_caption("SPECIMEN ZERO DOES NOT OBEY — IT WAKES UP.", "SUB-DECK 0 // CONTAINMENT SHATTERED", style_mode="alert")

    thought "A blinding blue shockwave shatters the thick glass! I tackle Elena out of the blast as Hale slams hard against the wall—knocked out cold!"

    hide screen cinematic_letterbox
    scene bg exec_vault_2 at cam_handheld_alert, vfx_resonance_ambient(0.36) with shot_dissolve
    show elena determined at stage_left, focus_on
    show kira aiming at stage_right, focus_off

    elena "The inner door's jammed—Priya is still inside! If the ring explodes, the whole deck goes!"
    kira "Mercer—hit the dampener console! Calm that wave while I force the vault door open!"

    ## MINI-GAME 6: Containment Ring Frequency Dampener
    play music "audio/bgm/bgm_minigame_focus.mp3" fadeout 0.4 fadein 0.4
    window hide
    call screen mg_containment_ring
    if _return == "solved":
        $ mg_dampener_solved = True
        $ adjust_o2(5)
        $ adjust_morale(6)
        $ adjust_affinity("elena", 2)
        $ adjust_affinity("kira", 2)
        play sound "audio/sfx/signal_lock.wav"
        thought "Four clean counter-pulses lock in—the screaming rings slow to a quiet hum!"
    else:
        play sound "audio/sfx/signal_lock.wav"
        thought "The emergency dampener cuts the ring's main power just in time!"

    hide elena with quick_dissolve
    hide kira with quick_dissolve

    ## FULL-MOTION NON-SKIPPABLE DR. PRIYA NAIR EXTRACTION CUTSCENE + CG!
    window hide
    play music "audio/bgm/bgm_subdeck_anomaly.mp3" fadeout 0.4 fadein 0.8
    show screen cinematic_letterbox
    scene vid ep2_priya_rescue with beat_dissolve
    call screen cutscene_lock(9.90)
    scene cg ep2_priya_rescue at cam_push_in(10.0, 1.07), vfx_cryo_flashlight(0.88) with beat_dissolve
    call screen kinetic_caption("Through broken glass and freezing mist, we pull Dr. Priya Nair out alive.", "CARGO VAULT C // RESCUE COMPLETE", style_mode="cinematic", accent="#F2B84B")

    $ flag_priya_rescued = True
    $ adjust_affinity("priya", 2)

    thought "Kira kicks the bent door open and we lift Priya out—covered in frost, shivering, barely standing."

    hide screen cinematic_letterbox
    hide screen vfx_alert_sweep
    scene bg exec_vault_2 at bg_cinematic, vfx_resonance_ambient(0.24) with shot_dissolve
    show priya injured at stage_trio_center, focus_on
    show elena determined at stage_trio_left, focus_off
    show kira aiming at stage_trio_right, focus_off

    elena "Easy, Priya—I've got you. Breathe slow, you're freezing."
    priya "E-Elena...? And you're the Mediator from Earth?"
    mc "[player_name] Mercer. We found your chip in Locker 4B. Hale's down—you're safe."

    show priya injured at pos_trio_center, focus_on
    priya "Wait... don't celebrate yet. When Hale overloaded the ring, I was right next to the glass..."
    priya "It wasn't trying to break out. It fired a giant signal deep into space—like a lighthouse calling something."

    ## ------------------------------------------------------------------------
    ## EPISODE 2 CLIFFHANGER — VANGUARD-IV ARRIVES EARLY
    ## ------------------------------------------------------------------------
    $ set_blackout_time(34, 0)
    play sound "audio/sfx/alert_klaxon.wav"
    with shake_light

    window hide
    call screen kinetic_caption("WARSHIP VANGUARD-IV — ARRIVING IN 45 MINUTES", "THREE ARMED BOARDING SHUTTLES INBOUND", style_mode="alert")

    $ unlock_log("log_ep2_vanguard_arrival")
    play sound "audio/sfx/datapad_ping.wav"

    aria "ALERT. HELIOS WARSHIP VANGUARD-IV HAS ARRIVED ONE DAY EARLY."
    aria "THREE ARMED BOARDING SHUTTLES HEADED FOR DOCKING BAY 04. ARRIVAL IN FORTY-FIVE MINUTES."

    show kira aiming at pos_trio_right, focus_on
    show priya injured at pos_trio_center, focus_off
    kira "Forty-five minutes?! They're not here to save us—they're here to wipe the witnesses and steal that crystal!"

    show priya determined at pos_trio_center, focus_on
    show kira aiming at pos_trio_right, focus_off
    priya "If VANGUARD-IV moves Specimen Zero without shutting down its signal, whatever heard that beacon is coming straight here. Hold Docking Bay 04 and I'll shut it down!"

    show elena determined at pos_trio_left, focus_on
    show priya determined at pos_trio_center, focus_off
    if flag_ep2_kiss_elena:
        elena "You promised you'd come back to me, [player_name]. Looks like we fight side by side from here."
    elif flag_ep2_kiss_kira:
        show kira warm at pos_trio_right, focus_on
        show elena determined at pos_trio_left, focus_off
        kira "Told you we'd finish our talk later, Mercer. First let's ruin their boarding party."
    elif flag_ep2_solo_prep:
        elena "Hale's down, Tomas holds Engineering, and Priya's alive. What's the call, Mediator?"
    else:
        elena "Hale's down, Priya's safe, and we have the truth. What's the play, [player_name]?"

    mc "We don't give them the airlocks—and we don't give them Specimen Zero. Call Tomas. If VANGUARD-IV wants this station, they're going through all of us."

    hide priya with quick_dissolve
    hide elena with quick_dissolve
    hide kira with quick_dissolve
    hide screen vfx_cryo_mist
    window hide
    stop music fadeout 2.0
    scene black with slow_fade
    pause 0.6

    $ hud_visible = False
    $ alert_mode = False

    ## Automated Episode 02 Save + Stylized A.R.I.A. Archive System Confirmation
    $ _saved_slot_name = auto_archive_ep2_complete()
    play sound "audio/sfx/datapad_ping.wav"
    call screen kinetic_caption("MISSION PROGRESS AUTOMATICALLY SAVED TO " + _saved_slot_name + ".", "A.R.I.A. // AUTOMATED ARCHIVE PROTOCOL — EPISODE 02 COMPLETE", style_mode="tactical", accent="#00E5C3", min_wait=0.6, auto_dur=3.8)

    if renpy.loadable("episodes/ep3_breach_protocol.rpy"):
        call screen episode2_summary_card
    call ep2_credits_roll from _call_ep2_credits_roll
    return
