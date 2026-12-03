## ============================================================================
## STATION IX — EPISODE 01: DEAD SIGNAL (Hours 72 -> 58)
## Dynamic Multi-Pose Blinking Sprites + Background Staging
## ============================================================================

label ep1_start:

    ## Cinematic Episode 1 Title Card
    window hide
    scene black
    show screen episode_title_card("EPISODE 01", "DEAD SIGNAL", "ORBITAL RELAY STATION IX // HYPERION-IV")
    pause 4.1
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

    play music "audio/bgm/station_orbit_theme.wav" fadein 2.0
    show screen vfx_orbital_dust
    scene bg observation_deck at bg_cinematic with slow_fade

    thought "Three hundred million kilometers from the nearest jump-gate, silence has weight."
    thought "Beyond the curved viewport, Hyperion-IV fills half the sky—a colossal ocean of bruised indigo and molten amber storms. Above its horizon hangs Nereid-B, pale as a shard of bone."
    thought "Somewhere beneath that ice, Helios-Vanguard has spent nine months digging. And for the past six weeks, Station IX has been bleeding power, sleep, and people."

    play sound "audio/sfx/airlock_hiss.wav"
    pause 0.3

    show hale neutral at stage_left, focus_on
    show kira neutral at stage_right, focus_off

    hale "Ah—[player_name] Mercer. Forgive the spartan docking welcome. Out here, hospitality always loses to orbital mechanics."

    thought "Director Marcus Hale smiles like a man who rehearses warmth in a mirror. Silver-streaked hair, immaculate charcoal lapel, gold corporate pin catching the gas giant's light."
    thought "Two paces behind his right shoulder stands someone who isn't smiling at all."

    show hale neutral at focus_off
    show kira tense at focus_on

    thought "Matte-black tactical vest. Steel-blue eyes that have already measured my height, my stride, and whether my carry-case holds a sidearm."

    show kira neutral at focus_off
    show hale smug at focus_on

    hale "Allow me to introduce my Chief of Security, Kira Solis. She keeps eighty-four overworked specialists from tearing the hull open when the coffee synth breaks."

    show hale neutral at focus_off
    show kira neutral at focus_on

    kira "Mediator."
    kira "Your audit docket says you're here for power fluctuations and morale. Funny—Oversight usually sends a junior analyst for flickering lights, not a crisis troubleshooter."

    show kira neutral at focus_off

    menu:
        "How do you open the room?"

        "{color=#00E5C3}DIRECT  //{/color}  \"Funny—stations with nothing to hide don't greet an auditor with armed security.\"":
            $ adjust_affinity("kira", 1)
            $ adjust_affinity("hale", 1)
            $ flag_kira_respected = True
            mc "Funny—stations with nothing to hide don't greet an infrastructure auditor with tactical security at the airlock."
            show kira warm at focus_on
            thought "For half a second, the corner of Kira's mouth twitches—not quite a smile, more like the grudging acknowledgment of a clean parry."
            kira "Fair hit, Mercer. I like people who don't pretend they're blind."
            show kira neutral at focus_off
            show hale smug at focus_on
            hale "Chief Solis takes her oath literally. Which is precisely why you'll find Station IX spotless."

        "{color=#68D8FF}MEASURED  //{/color}  \"I'm here to make sure your crew gets home alive, Chief. Nothing more.\"":
            $ adjust_affinity("kira", 1)
            $ adjust_morale(2)
            mc "Oversight sent me because three power brownouts in six weeks is how deep-space stations lose hulls. I'm here to keep eighty-four people breathing—not hunt scapegoats."
            show kira neutral at focus_on
            kira "...Words are cheap at docking, Mercer. Let's see if you still talk like that after a shift on Deck 3."
            show kira neutral at focus_off
            show hale neutral at focus_on
            hale "Admirable focus. You'll get along famously with Dr. Vance."

        "{color=#E8B858}PROBE HALE  //{/color}  \"Let's start with the Nereid-B survey telemetry delays, Director.\"":
            $ adjust_affinity("hale", 2)
            mc "Then let's save time, Director. Oversight flagged delayed packets from your Nereid-B drill detachment and a fourteen percent jump in medical leave. Where do we start?"
            show hale tense at focus_on
            thought "Hale's cordial mask freezes for a fraction of a heartbeat—just long enough for Kira's gaze to flick sideways toward him."
            hale "Hyperion-IV's magnetosphere chews up tightbeam packets like static, [player_name]. As for medical leave—deep-orbit fatigue. Nothing a week of calm mediation won't cure."
            show hale neutral at focus_off

    show hale neutral at focus_on
    hale "Come. Let me show you our quantum relay telemetry before we head down to—"

    ## ------------------------------------------------------------------------
    ## SCENE 2: DEAD SIGNAL — THE 72-HOUR BLACKOUT
    ## ------------------------------------------------------------------------
    stop music fadeout 0.3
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

    play music "audio/bgm/alert_tension.wav" fadein 1.0
    scene bg observation_alert at cam_handheld_alert with flash_red
    pause 0.7

    thought "The floor bucks beneath my boots—a deep, metallic groan vibrating up through the spine of the station."
    thought "Directly above the side console, the glowing cyan hologram of Earth's relay network shatters into jagged crimson static."

    aria "CRITICAL ALERT. EARTH-ORBIT QUANTUM CARRIER LOST. BACKUP TIGHTBEAM ARRAY UNRESPONSIVE."
    aria "ESTIMATED BLACKOUT WINDOW: SEVENTY-TWO HOURS. SECONDARY ALERT: DECK 3 OXYGEN SCRUBBER STACK 3B PRESSURE LOSS DETECTED."

    $ unlock_log("log_blackout_alert")

    show hale tense at stage_left, focus_on
    show kira tense at stage_right, focus_off

    hale "Damn it—the magnetospheric front hit six hours early!"
    thought "His pulse should be spiking. Instead, his eyes dart straight to his wrist terminal—checking a countdown he already expected."

    show hale tense at focus_off
    show kira tense at focus_on

    kira "Earth link is flatlined, Director. And Deck 3 just dropped eight percent O2 in forty seconds—that's not a solar storm!"

    show kira tense at focus_off
    show hale tense at focus_on

    hale "Lock down Sector 01 and seal the Executive Deck until I can assess the relay core. Chief Solis—keep civilian personnel clear of the lower junctions. That is an order."

    hide hale with quick_dissolve
    play sound "audio/sfx/airlock_hiss.wav"
    with shake_light

    thought "Before I can even challenge him, Hale steps cleanly into the armored executive lift—and the bulkhead locks slam shut with a deafening pneumatic hiss."

    show kira tense at stage_center, focus_on
    thought "Left alone under the pulsing crimson beacons, Kira stares at the sealed lift door for one taut second. Then she turns her steel gaze straight on me."

    kira "Stay right where I can see you, Mercer."
    mc "Your Director just sealed himself behind titanium while Deck 3 vents breathable air. You can stand here guarding an empty room, or you can follow me to the Reactor Bay."

    show kira tense at react_startle
    kira "You don't give orders on my station."
    mc "I'm not giving orders. I'm keeping eighty-four people from suffocating."

    ## ------------------------------------------------------------------------
    ## SCENE 3: CORRIDOR STANDOFF — KIRA SOLIS
    ## ------------------------------------------------------------------------
    $ set_location("CENTRAL SPINE CORRIDOR // SECTOR 02")
    $ set_blackout_time(71, 44)
    play sound "audio/sfx/airlock_hiss.wav"
    scene bg corridor_alert at cam_handheld_alert with med_dissolve

    thought "Emergency strobes bleed crimson down the brushed steel ribs of Sector 02. Somewhere behind a sealed hatch, crew voices shout over the hiss of rerouted vents."
    thought "Halfway to the Deck 3 lift, Kira steps squarely across my path—close enough that I can smell ozone and cold gun oil."

    show kira tense at stage_closeup, focus_on

    kira "Hold it."
    kira "Twelve hours after you dock, Earth goes dark and our primary O2 stack blows a gasket. Give me one good reason I shouldn't lock you in a holding berth until comms come back."

    menu:
        "How do you handle Kira's confrontation?"

        "{color=#00E5C3}SYSTEMS ANALYSIS  //{/color}  \"Check A.R.I.A.'s weather array. Solar flux is normal. Someone faked the storm.\"":
            $ adjust_affinity("kira", 2)
            $ flag_kira_respected = True
            $ flag_found_relay_override = True
            mc "Pull up the raw external weather feed on your cuff, Solis. Solar flux is within eleven percent of baseline. No storm knocked out that relay—someone killed it from inside."
            show kira vulnerable at focus_on
            thought "She doesn't blink. Her fingers flick across her holographic wrist-cuff, pulling up the live weather telemetry string I just named."
            thought "I watch the exact moment the numbers hit her. Her jaw tightens."
            kira "...Eleven point two percent. And the diagnostic override carries an Executive token."
            mc "Still think I'm the threat in this hallway?"
            show kira warm at focus_on
            kira "No. Which means whatever is happening on this station just got a hell of a lot uglier."
            kira "Move, Mercer. I've got your six down to Deck 3."

        "{color=#68D8FF}CALM AUTHORITY  //{/color}  \"Put your hand off that baton, Kira. Panic kills faster than thin air.\"":
            $ adjust_affinity("kira", 1)
            $ adjust_morale(3)
            mc "Take a breath and look at my hands. No weapon, no override key, and my pulse is slower than yours. If we fight each other in a hallway while O2 bleeds out, nobody wins."
            show kira neutral at focus_on
            thought "For two heartbeat counts, the silence stretches razor-thin. Then her shoulders drop half an inch—her hand leaves the baton."
            kira "...You're either ice-cold or insane, Mediator."
            mc "Useful traits in a blackout. Coming?"
            kira "Right behind you. Try anything clever and you'll still eat deck plating."

        "{color=#FF7B6B}DEFY HER  //{/color}  \"Arrest me if you want—and explain to the crew why they're choking.\"":
            $ adjust_affinity("kira", -1)
            mc "Go ahead—cuff me. Drag me to the brig while Tomas Reyes tries to weld a blown O2 manifold alone. See how well your corporate badge holds up when the air runs dry."
            show kira tense at focus_on
            kira "Don't lecture me about this crew. I've bled to keep them safe."
            kira "Get to the lift. If you're lying to me, I won't need a brig."

    ## ------------------------------------------------------------------------
    ## SCENE 4: REACTOR & O2 SCRUBBER BAY — SABOTAGE ON DECK 3
    ## ------------------------------------------------------------------------
    $ set_location("REACTOR & O2 SCRUBBER BAY // DECK 03")
    $ set_blackout_time(71, 18)
    $ station_o2 = 81
    play sound "audio/sfx/airlock_hiss.wav"
    scene bg reactor_bay at cam_handheld_alert with med_dissolve

    thought "Heat and sharp chemical coolant hit me the second the blast doors part. Scrubber Stack 3B towers thirty feet overhead, coughing ghostly ribbons of vapor across the catwalk."

    show tomas tense at stage_left, focus_on
    show kira neutral at stage_right, focus_off

    tomas "About damn time! Tell me one of you brought a functioning brain and not another corporate memo!"

    mc "[player_name] [player_surname]—Systems Mediation. Talk to me, Tomas. How bad is Stack 3B?"

    tomas "Bad enough that we're bleeding a percent of breathable air every three minutes! Look at this—"

    show tomas neutral at focus_on
    thought "Tomas holds up a thumb-sized charred circuit wedge with scorched micro-pins."

    tomas "Thermal cutoff bypass shim. Somebody climbed into the manifold duct, bridged the safety relay, and forced a controlled pressure dump. Clean work, too—not enough to pop the hull, just enough to bleed our reserves."

    show tomas neutral at focus_off
    show kira tense at focus_on

    kira "Sabotage. Why bleed oxygen slowly instead of blowing the whole stack?"

    mc "Helios Maritime Protocol 14."
    thought "Both of them snap their heads toward me."

    mc "If station O2 drops below forty percent, the emergency hull-distress beacon fires automatically on an unencrypted band—bypassing every executive comms lock on board."

    show kira vulnerable at focus_on
    thought "For the first time since I met her, Kira looks genuinely shaken."
    kira "Someone on this crew was desperate enough to choke us... just to scream for help."

    show kira tense at focus_off
    show tomas tense at focus_on

    tomas "Philosophy later! The manifold's still venting! I can arc-weld the bypass shut right now and save our air—but it'll fry the shim's encryption trace to ash."
    tomas "Or you hold the manual pressure valve while I pull the intact chip so we can trace whose clearance printed it. Costs us four minutes of air. Your call, Mediator!"

    menu:
        "Stack 3B is bleeding oxygen. What's the call?"

        "{color=#FFB020}PRESERVE EVIDENCE  //{/color}  \"Pull the chip intact. I'll hold the pressure valve—we need proof.\"":
            $ flag_scrubber_evidence = True
            $ adjust_o2(-4)
            $ adjust_affinity("tomas", 2)
            $ adjust_affinity("elena", 1)
            mc "Pull the chip intact! If we burn the proof, Hale pins this on 'equipment failure' and buries us all. I've got the manual valve!"
            play sound "audio/sfx/airlock_hiss.wav"
            with shake_light
            thought "Scalding condensation bites through my sleeves as I heave the manual wheel down, muscles burning while Tomas works with surgeon's precision inside the sparking housing."
            show tomas warm at focus_on
            tomas "Got it! Chip's clean—and seals are locked! O2 bleed stopped!"
            $ set_deck_status("reactor", "STRAINED")
            $ unlock_log("log_scrubber_forensics")
            tomas "You've got nerve, [player_name]. Half the suits from Earth would've fainted at the steam."
            show tomas warm at focus_off
            show kira neutral at focus_on
            kira "Risky call. Four percent O2 might be the difference between life and death on Day Three... but now we have teeth."

        "{color=#00E5C3}SAVE AIR FIRST  //{/color}  \"Fry it and seal the manifold NOW. Every breath counts.\"":
            $ flag_scrubber_fast_patch = True
            $ adjust_o2(4)
            $ adjust_morale(5)
            $ adjust_affinity("kira", 1)
            $ adjust_affinity("tomas", 1)
            mc "Burn the bypass and slam the seal shut—now! Evidence won't matter if the lower decks pass out before Hour 48!"
            play sound "audio/sfx/airlock_hiss.wav"
            with shake_light
            thought "Blue plasma flares off Tomas's arc-welder. The screaming vent dies to a low steady thrum as green status bars blink back online across the catwalk."
            show tomas warm at focus_on
            tomas "Seals holding at eighty-five percent! Fast call, Mediator—you just bought this station six extra hours of clean air."
            $ set_deck_status("reactor", "STABILIZED")
            show tomas warm at focus_off
            show kira warm at focus_on
            kira "Smart. You prioritized survival over politics. I can work with that."

    show kira neutral at focus_on
    kira "I'm sweeping the maintenance ducts for whoever planted that shim. You should check Medbay—Dr. Vance had three panic cases brought in the minute the klaxons fired."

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

    stop music fadeout 1.4
    scene black with slow_fade
    pause 0.5
    play music "audio/bgm/medbay_intimate.wav" fadein 2.0
    show screen vfx_orbital_dust
    scene bg medbay at bg_cinematic with slow_fade

    thought "Five hours into the blackout, Station IX shifts into low-power conservation mode. The harsh alarms have quieted to a watchful hum."
    thought "Inside the Medbay, the only warm light comes from a single amber desk lamp casting honeyed shadows across diagnostic glass. Beyond the partition, bio-pods glow faint cyan."

    show elena vulnerable at stage_center, focus_on

    thought "Dr. Elena Vance stands over a scatter of neural readouts, her chestnut hair loosely pinned back with stray strands framing tired hazel eyes. Even exhausted, there is a quiet gravity to her—the kind that makes a panicking room exhale."

    elena "If you're here for mild hypoxia, take a seat on Pod Two. If you're here with another corporate waiver from Director Hale, you can leave it in the incinerator."

    mc "Neither. I brought two cups of actual synth-espresso Tomas hid behind the reactor pipes—and I figured nobody's asked how the doctor is holding up."

    show elena warm at focus_on
    thought "She looks up—really looks at me—and something tight behind her eyes softens into an unexpected, breathtakingly warm smile."

    elena "You must be [player_name] Mercer. Tomas messaged me that our new Mediator didn't flinch when Stack 3B blew."
    elena "And... thank you. Honestly, I forgot what warm caffeine tastes like."

    thought "Her fingers brush mine as she takes the mug. Her hands are cool—and trembling just faintly from sixteen hours without sleep."

    show elena neutral at focus_on
    elena "Come here. Quietly. I need to show someone who isn't on Marcus Hale's leash."

    thought "She taps the translucent glass screen. Four glowing teal waveforms rise and fall in eerie, unnatural symmetry."

    show elena tense at focus_on
    elena "Those are four drill technicians who returned from Nereid-B three days ago. No viral agents. No gas leaks. Yet every single one of them suffers identical migraines—and identical REM theta spikes at the exact same millisecond."
    elena "When they wake up, they all ask the same question: 'Why is the floor humming?'"

    $ unlock_log("log_medbay_anomaly")

    mc "And Hale?"

    show elena vulnerable at focus_on
    elena "He sealed their medical charts this morning, moved their locked ice-core crate into Sub-Deck 0, and told me to prescribe sedatives. Twelve hours later, Earth goes dark."
    elena "I've kept eighty-four people glued together for two years, [player_name]. I can stitch ruptured lungs. I can't fight a ghost locked under the floor."

    menu:
        "Elena's exhaustion is finally showing. How do you respond?"

        "{color=#4CE8D0}WARM & CLOSE  //{/color}  Gently cover her trembling hand. \"You're not carrying this station alone anymore, Elena.\"":
            $ adjust_affinity("elena", 2)
            $ flag_elena_confided = True
            $ adjust_morale(3)
            show elena blush at react_lean_close
            thought "I reach across the illuminated console and rest my hand gently over hers. She stills—caught off guard—before turning her palm upward so her fingers lace lightly with mine."
            mc "Look at me, Elena. You don't have to carry eighty-four lives on your shoulders by yourself anymore. Whatever Hale locked under Sub-Deck 0, we face it together."
            elena "...Careful, [player_name]. Say things like that at two in the morning in a blackout, and I might actually start believing I can breathe again."
            thought "Her thumb brushes once across my knuckles—a fleeting, electric warmth that lingers long after she reluctantly draws back."

        "{color=#68D8FF}STEADY & ANALYTICAL  //{/color}  \"Send me the encrypted scans. I'll cross-reference them with the blackout.\"":
            $ adjust_affinity("elena", 1)
            $ flag_elena_confided = True
            mc "Forward the raw theta charts to my Datapad. If the Nereid-B sample emits low-frequency resonance, that explains both your patients and the quantum relay interference."
            show elena warm at focus_on
            elena "God... someone who actually listens to data instead of spinning it. Sending them now."
            elena "Just promise me you won't go knocking on Sub-Deck 0 alone, alright?"

    ## ------------------------------------------------------------------------
    ## SCENE 6: QUIET CYCLE — CHOOSE YOUR ALLY (ROMANCE SPOTLIGHT)
    ## ------------------------------------------------------------------------
    $ set_blackout_time(62, 15)

    thought "My wrist terminal vibrates softly—two simultaneous pings lighting up the dim medbay glass."
    thought "Elena glances toward the viewport corridor, slipping off her heavy med-coat. 'I have twenty minutes before the next vitals round... walk with me up to the Observation Deck? I need to see something bigger than metal walls.'"
    thought "At the exact same instant, an encrypted security text flashes from Kira Solis: 'Mercer. Mess Hall. Five minutes. Found something in Hale's security cache you need to see before sunrise.'"

    menu:
        "Twenty minutes before the next cycle shift. Who do you spend this quiet hour with?"

        "{color=#4CE8D0}DR. ELENA VANCE  //{/color}  Walk with Elena to the Observation Deck overlooking Hyperion-IV":
            $ flag_ep1_night_route = "elena"
            jump ep1_route_elena

        "{color=#FF7B6B}KIRA SOLIS  //{/color}  Meet Kira in the empty Mess Hall to inspect Hale's encrypted cache":
            $ flag_ep1_night_route = "kira"
            jump ep1_route_kira


## ============================================================================
## EPISODE 1 SPOTLIGHT A — DR. ELENA VANCE (OBSERVATION DECK)
## ============================================================================
label ep1_route_elena:
    $ set_location("OBSERVATION DECK // LOW-POWER CYCLE")
    $ adjust_affinity("elena", 2)

    scene bg observation_deck at bg_cinematic with slow_fade
    show elena warm at stage_closeup, focus_on

    thought "With the overhead strips dimmed to ten percent, Hyperion-IV becomes a cathedral of swirling gold and shadow. Its warm reflection paints the curve of Elena's collarbone and turns her hazel eyes to liquid amber."

    elena "When I first took this contract, I used to come up here every night just to remind myself Earth was still somewhere behind that horizon."
    elena "Tonight it feels like we're the last two people left in the universe."

    show elena vulnerable at focus_on
    thought "She leans her elbows on the cold railing, close enough that a stray lock of dark hair brushes my shoulder."

    mc "Are you scared, Elena?"

    elena "Terrified. Not of dying—I've seen enough trauma bays to make peace with that. I'm terrified of watching good people turn on each other when the air gets thin."
    show elena blush at focus_on
    elena "And then you walk off a shuttle, calm as still water, bringing me stolen coffee and taking the weight right out of my hands."

    menu:
        "The viewport glass hums softly around you."

        "Step closer and tuck the loose strand of hair behind her ear.":
            $ adjust_affinity("elena", 2)
            show elena blush at react_lean_close
            thought "I lift a hand slowly—giving her every second to pull away. She doesn't. Instead, her eyes flutter half-closed as my fingertips brush her cheek and tuck the stray lock behind her ear."
            elena "[player_name]..."
            mc "We're going to get everyone through these seventy-two hours, Elena. Including you."
            thought "Her breath catches softly—warm against my chin as she leans her forehead against mine for one fragile, suspended heartbeat, the whole raging gas giant spinning silently behind us."

        "Stand shoulder-to-shoulder with her and watch the storm bands.":
            $ adjust_affinity("elena", 1)
            show elena warm at focus_on
            mc "Then hold onto that stillness whenever the station starts shaking. I'm not going anywhere."
            elena "Good. Because I don't think I'd survive this blackout if you did."
            thought "Her shoulder presses gently against mine, her fingers hooking lightly around my cuff as we watch Nereid-B drift through the starlight."

    jump ep1_cliffhanger


## ============================================================================
## EPISODE 1 SPOTLIGHT B — KIRA SOLIS (CREW MESS HALL)
## ============================================================================
label ep1_route_kira:
    $ set_location("CREW MESS COMMONS // DECK 03")
    $ adjust_affinity("kira", 2)

    stop music fadeout 1.2
    play music "audio/bgm/station_orbit_theme.wav" fadein 1.5
    scene bg mess_hall at bg_cinematic with slow_fade
    show kira neutral at stage_closeup, focus_on

    thought "The cramped Mess Hall is empty save for the low hum of the ration dispensers and three warm pendant pools cutting through the gloom. Kira sits backwards on a steel booth bench, a dark encryption slate glowing beside an untouched mug."

    kira "You came. Half expected you to stay tucked up in Medbay with the good doctor."

    mc "You said you had something from Hale's security cache. And I don't ignore a security chief who suddenly wants to talk off-record."

    show kira tense at focus_on
    thought "Kira slides the slate across the scratched steel table. Her hand stays resting on the edge—steel-blue eyes locked onto mine."

    $ unlock_log("log_kira_directive")

    kira "Directive 09-BLACK. Sent to my terminal twelve hours before you docked. Hale ordered me to keep you off the Executive Deck until a Helios retrieval frigate—the VANGUARD-IV—reaches orbit in seventy-two hours."

    mc "Seventy-two hours. The exact duration of our 'solar blackout.'"

    show kira vulnerable at focus_on
    kira "I didn't know he was going to choke the station to buy time. And I sure as hell didn't sign up to play prison guard over eighty-four civilians for whatever corporate prize is sitting in Sub-Deck 0."

    thought "She stands up and walks around the edge of the table—stopping barely a foot away. There's no weapon in her hand now, just raw, coiled intensity."

    show kira blush at react_lean_close
    kira "If I burn Directive 09-BLACK, Helios strips my rank and buries me in an orbital cell. So look me in the eye, [player_name]—and don't lie to me."
    kira "Are you really the one honest person left on this tin can?"

    menu:
        "Kira is closer than she's ever let anyone stand."

        "Hold her gaze without flinching. \"Stand with me, Kira. I won't let you burn alone.\"":
            $ adjust_affinity("kira", 2)
            $ flag_kira_respected = True
            mc "Look at me, Kira. I don't work for Hale's cover-up—I work for the people breathing this air. If you cross that line with me, I swear on my life you won't stand there alone."
            show kira blush at focus_on
            thought "For a heartbeat, the fierce corporate watchdog vanishes—replaced by a woman who has guarded her own back for so long she barely remembers what partnership feels like."
            thought "Her fingers catch the collar of my jacket—not a threat, a quiet, electric claim—pulling me an inch closer."
            kira "...Damn you, Mercer. Do you have any idea how dangerous it is to make me trust you?"
            mc "Then I'll just have to prove I'm worth the risk."
            show kira warm at focus_on
            kira "You'd better. Because from tonight on, you're stuck with me."

        "Offer a steady hand. \"We're partners, Chief. Let's tear Hale's lock wide open.\"":
            $ adjust_affinity("kira", 1)
            $ flag_kira_respected = True
            mc "No lies, no corporate spin. You and me—we keep this crew alive and drag the truth out of Sub-Deck 0."
            show kira warm at focus_on
            thought "Her grip is firm, warm, and lingering half a second longer than strictly professional."
            kira "Deal, Mediator. God help Marcus Hale."

    jump ep1_cliffhanger


## ============================================================================
## SCENE 7: CLIFFHANGER — THE SIGNAL FROM SUB-DECK 0
## ============================================================================
label ep1_cliffhanger:
    $ set_blackout_time(58, 5)
    $ alert_mode = True
    $ set_deck_status("exec", "CRITICAL")

    stop music fadeout 0.4
    play sound "audio/sfx/comms_static.wav"
    with flash_red
    play music "audio/bgm/alert_tension.wav" fadein 0.8

    thought "Suddenly—both of our terminals violently chime at once. Not a station broadcast. A raw, jagged local pulse tearing straight through the deck shielding."

    play sound "audio/sfx/datapad_ping.wav"
    $ unlock_log("log_subdeck_ping")

    aria "WARNING: UNAUTHORIZED LOCAL TRANSMISSION DETECTED. ORIGIN: SUB-DECK 0 — CARGO VAULT C."

    comms "« ...IF ANYONE RECEIVES THIS—DO NOT LET HALE POWER THE CONTAINMENT RING! »"
    comms "« IT ISN'T MINERAL. IT'S LISTENING TO US! CHECK THE MESS HALL VENTILATION LOCKERS BEFORE O2 DROPS BELOW— »"

    play sound "audio/sfx/comms_static.wav"
    with shake_light

    thought "The voice cuts off in a shriek of harmonic static—a low, crystalline hum vibrating faintly beneath the soles of our boots."

    if flag_ep1_night_route == "elena":
        show elena tense at stage_center, focus_on
        elena "[player_name]... did you feel that through the floor? That's the exact frequency my patients were screaming about."
        mc "Someone's still alive down in Sub-Deck 0—and Hale just cut their carrier."
        elena "Then we don't have seventy-two hours. We barely have tonight."
    else:
        show kira tense at stage_center, focus_on
        kira "Cargo Vault C is supposed to be unmanned. Who the hell did Hale lock down there?!"
        mc "Whoever sabotaged the scrubbers—or whoever tried to warn us. And whatever they pulled off Nereid-B isn't dormant anymore."
        kira "Lock your Datapad, Mercer. Tomorrow we break into Sub-Deck 0."

    hide screen vfx_orbital_dust
    window hide
    stop music fadeout 2.0
    scene black with slow_fade
    pause 0.6

    $ hud_visible = False
    $ alert_mode = False

    ## Display Interactive Episode 1 Completion & Stats Debrief
    call screen episode_summary_card
    return
