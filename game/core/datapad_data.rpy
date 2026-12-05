## ============================================================================
## STATION IX — Station Datapad Database (Logs, Dossiers, Telemetry)
## ============================================================================

init python:
    LOGS_DB = {
        "log_welcome_brief": {
            "code": "DIR-IX-409",
            "title": "Helios-Vanguard Mediation Directive",
            "sender": "OVERSIGHT DIVISION // EARTH-ORBIT",
            "timestamp": "CYCLE 412.08 — PRE-BLACKOUT",
            "classification": "CONFIDENTIAL",
            "body": (
                "ASSIGNMENT: Orbital Relay Station IX (Hyperion-IV System)\n"
                "ROLE: Chief Systems Mediator & Infrastructure Troubleshooter\n\n"
                "Over the past six weeks, Station IX has logged three unscheduled "
                "power dips, a 14% spike in medical leave, and delayed telemetry "
                "packets from its Nereid-B survey detachment. Station Director "
                "Marcus Hale attributes all anomalies to Hyperion-IV magnetospheric "
                "interference.\n\n"
                "Your mandate: Audit life-support integrity, stabilize crew morale, "
                "and file an independent systems report within 96 hours."
            ),
        },
        "log_blackout_alert": {
            "code": "SYS-ERR-7200",
            "title": "A.R.I.A. Quantum Relay Flatline",
            "sender": "A.R.I.A. CORE DAEMON",
            "timestamp": "BLACKOUT T-72:00:00",
            "classification": "CRITICAL ALERT",
            "body": (
                "EARTH-ORBIT QUANTUM CARRIER: [SIGNAL LOST]\n"
                "BACKUP TIGHTBEAM ARRAY: [UNRESPONSIVE]\n"
                "ESTIMATED RE-ACQUISITION WINDOW: 72 HOURS 00 MINUTES\n\n"
                "DIAGNOSTIC NOTE: External solar flux sensors read within 11% of "
                "nominal baseline. Discrepancy flagged between external weather "
                "array and carrier drop. Manual diagnostic override initiated by "
                "AUTH_TOKEN: [REDACTED // EXECUTIVE CLEARANCE]."
            ),
        },
        "log_scrubber_forensics": {
            "code": "ENG-03-SAB",
            "title": "Deck 3 O2 Manifold Sabotage Trace",
            "sender": "TOMAS REYES // LIFE SUPPORT",
            "timestamp": "BLACKOUT T-70:18:00",
            "classification": "EVIDENCE",
            "body": (
                "Recovered bypass shim from Primary Scrubber Stack 3B.\n\n"
                "This wasn't metal fatigue. Someone cleanly bridged the thermal "
                "cutoff relay to force a controlled vent—just enough to drop "
                "station O2 below statutory safety thresholds without blowing "
                "the hull seals.\n\n"
                "Why? Under Helios Maritime Protocol 14, a drop below 40% O2 "
                "automatically fires the unencrypted distress beacon—overriding "
                "executive comms locks."
            ),
        },
        "log_medbay_anomaly": {
            "code": "MED-NEREID-07",
            "title": "Quarantined Neural Cluster — Nereid-B Team",
            "sender": "DR. ELENA VANCE // CMO",
            "timestamp": "BLACKOUT T-66:40:00",
            "classification": "MEDICAL RESTRICTED",
            "body": (
                "Four technicians rotated back from the Nereid-B ice-core drill "
                "site 72 hours ago. All four exhibit identical symptoms: acute "
                "migraines, synchronized REM-state theta bursts, and auditory "
                "echoes described as 'a harmonic hum under the deck plates.'\n\n"
                "Director Hale ordered their charts sealed and moved their sealed "
                "sample crate directly into Sub-Deck 0. Whatever they pulled from "
                "under that moon's ice is still active."
            ),
        },
        "log_kira_directive": {
            "code": "SEC-09-BLACK",
            "title": "Directive 09-BLACK (Intercepted Fragment)",
            "sender": "HELIOS CORPORATE SECURITY // ENCRYPTED",
            "timestamp": "BLACKOUT T-63:10:00",
            "classification": "EYES ONLY",
            "body": (
                "TO: CHIEF OF SECURITY K. SOLIS\n"
                "PRIORITY: BLACK-OMEGA\n\n"
                "Confirm containment of Payload ZERO on Sub-Deck 0. Mediation "
                "officer Mercer is NOT cleared for Nereid-B telemetry. Restrict "
                "access to Executive Deck until Retrieval Frigate VANGUARD-IV "
                "completes burn in 72 hours.\n\n"
                "ADDENDUM [SIGNED BY K. SOLIS — UNSENT DRAFT]:\n"
                "'You didn't tell me the scrubbers were failing. If Hale thinks "
                "I'm locking 84 people in a suffocating box for a rock, he's lost "
                "his mind.'"
            ),
        },
        "log_subdeck_ping": {
            "code": "PING-SUB0-99",
            "title": "Unauthorized Sub-Deck 0 Distress Pulse",
            "sender": "UNKNOWN LOCAL TERMINAL // SUB-DECK 0",
            "timestamp": "BLACKOUT T-58:05:00",
            "classification": "URGENT",
            "body": (
                "SIGNAL ORIGIN: SUB-DECK 0 — CARGO VAULT C\n"
                "ENCRYPTION: BROKEN\n\n"
                ">> 'IF ANYONE RECEIVES THIS—DO NOT LET HALE POWER THE CONTAINMENT "
                "RING. IT ISN'T MINERAL. IT'S LISTENING. CHECK THE MESS HALL "
                "VENTILATION LOCKERS BEFORE O2 DROPS BELOW 70—' [CARRIER SEVERED]"
            ),
        },
        "log_relay_decrypt": {
            "code": "SYS-DEC-09",
            "title": "Quantum Relay Carrier Intercept",
            "sender": "CORRIDOR RELAY BUS // MERCER DIAGNOSTIC",
            "timestamp": "BLACKOUT T-71:40:00",
            "classification": "CONFIDENTIAL EVIDENCE",
            "body": (
                "DECRYPTED HANDSHAKE PACKET FROM RELAY TRUNK 02:\n"
                "SOLAR_FLUX: +11.2% BASELINE (NON-DISRUPTIVE)\n"
                "AUTH_TOKEN: HALE-09 // EXECUTIVE MANUAL KILL-SWITCH\n\n"
                "CONCLUSION: Earth blackout was engineered locally three minutes "
                "prior to Orbital Arrival audit."
            ),
        },
        "log_specimen_harmonic": {
            "code": "MED-RES-742",
            "title": "7.42 Hz Non-Biological Standing Wave",
            "sender": "DR. ELENA VANCE & A. MERCER",
            "timestamp": "BLACKOUT T-66:15:00",
            "classification": "BIO-ANOMALY",
            "body": (
                "Harmonic bandpass isolation across all four Nereid-B survey "
                "technicians revealed identical phase-locked spikes at 7.42 Hz.\n\n"
                "Wave propagation vector points vertically downward beneath Medbay "
                "flooring toward Sub-Deck 0 Cargo Vault C."
            ),
        },
        "log_oversight_cipher": {
            "code": "OVR-PRIV-01",
            "title": "Oversight Private Eyes-Only Addendum",
            "sender": "OVERSIGHT DIRECTORATE // DEAD-DROP CHIP",
            "timestamp": "BLACKOUT T-62:55:00",
            "classification": "TOP SECRET",
            "body": (
                "MERCER: Six months ago Helios-Vanguard filed patents on an "
                "unlisted deep-core resonator pulled from Nereid-B.\n\n"
                "If Station IX enters unscheduled comms silence, verify life-support "
                "authority and prevent orbital extraction under any circumstances."
            ),
        },
        "log_shuttle_manifest": {
            "code": "DOCK-04-ICE",
            "title": "Nereid-B Shuttle Hoist Inspection",
            "sender": "DOCKING BAY 04 // FIELD NOTE",
            "timestamp": "BLACKOUT T-62:35:00",
            "classification": "FIELD INTEL",
            "body": (
                "Checked Survey Shuttle Boreas-II cargo winch in Docking Bay 04.\n\n"
                "Magnetic hoist clamps show hairline thermal stress from a 4.2-ton "
                "cryo-cylinder transferred directly to Sub-Deck 0 under guard—plus "
                "residual nitrogen frost emitting a faint crystalline click."
            ),
        },
        "log_ep2_ration_riot": {
            "code": "SEC-03-RIOT",
            "title": "Deck 3 Mess Hall Rationing Incident",
            "sender": "KIRA SOLIS // SECURITY LOG",
            "timestamp": "BLACKOUT T-54:20:00",
            "classification": "INCIDENT REPORT",
            "body": (
                "Station O2 dropped into Yellow Conservation (65%). Crew rumor "
                "confirmed Executive Deck sealed off with independent life support.\n\n"
                "Twelve deckhands attempted to force the galley bulkheads. Three "
                "minor injuries logged; containment held with Mercer's intervention."
            ),
        },
        "log_ep2_priya_chip": {
            "code": "SUB0-NAIR-KEY",
            "title": "Dr. Priya Nair's Hidden Data Chip",
            "sender": "DR. PRIYA NAIR // LEAD XENO-GEOLOGIST",
            "timestamp": "RECOVERED FROM MESS VENT LOCKER",
            "classification": "CRITICAL EVIDENCE",
            "body": (
                "Found smeared with dried blood inside Mess Hall Vent Locker 4B "
                "alongside a physical Sub-Deck 0 lift keycard.\n\n"
                "VOICE TRANSCRIPT: 'Hale locked me inside Cargo Vault C when I "
                "refused to ramp the magnetic ring past 40 megawatts. The crystal "
                "learns neural patterns. Every time he powers it, it answers back.'"
            ),
        },
        "log_ep2_quarantine_sync": {
            "code": "MED-QRT-02",
            "title": "Medbay Quarantine — Synchronized Awakening",
            "sender": "DR. ELENA VANCE // CMO",
            "timestamp": "BLACKOUT T-46:10:00",
            "classification": "BIO-ALERT",
            "body": (
                "All four Nereid-B drill technicians woke simultaneously during "
                "the 7.42 Hz power surge, repeating the exact same phrase:\n"
                "'THE ICE IS OPEN. OPEN THE RING.'\n\n"
                "Quarantine shutters engaged across Ward B."
            ),
        },
        "log_ep2_hale_manifesto": {
            "code": "EXEC-ZERO-00",
            "title": "Project HELIOS-ZERO Executive Brief",
            "sender": "DIRECTOR MARCUS HALE // VAULT TERMINAL",
            "timestamp": "BLACKOUT T-38:00:00",
            "classification": "BLACK-OMEGA",
            "body": (
                "Specimen Zero outputs self-sustaining zero-point harmonic flux "
                "exceeding fusion yield by four orders of magnitude.\n\n"
                "Earth Oversight would bury it in committee for fifty years. "
                "VANGUARD-IV extracts the core regardless of station casualties."
            ),
        },
        "log_ep2_vanguard_arrival": {
            "code": "RADAR-VGD-04",
            "title": "VANGUARD-IV Early Orbital Arrival",
            "sender": "A.R.I.A. LONG-RANGE SENSOR ARRAY",
            "timestamp": "BLACKOUT T-34:00:00",
            "classification": "EXTREME PRIORITY",
            "body": (
                "HELIOS RETRIEVAL FRIGATE VANGUARD-IV DROPPED OUT OF JUMP "
                "24 HOURS AHEAD OF SCHEDULE.\n\n"
                "INTERCEPT TRAJECTORY LOCKED ON STATION IX DOCKING BAY 04. "
                "ARMED BOARDING SHUTTLES LAUNCHING IN 45 MINUTES."
            ),
        },
    }

    DOSSIERS_DB = {
        "elena": {
            "name": "Dr. Elena Vance",
            "role": "Chief Medical Officer // Sector 02 Medbay",
            "accent": "#4CE8D0",
            "age": "33",
            "bio": (
                "Former deep-space trauma surgeon who took a three-year contract "
                "aboard Station IX to fund orbital neurology research. Warm, razor-sharp, "
                "and relentlessly self-sacrificing—she knows every crewmember's name, "
                "sleep deficit, and breaking point."
            ),
            "portrait_key": "elena_portrait",
        },
        "kira": {
            "name": "Kira Solis",
            "role": "Corporate Security Chief // Helios Tactical",
            "accent": "#FF7B6B",
            "age": "29",
            "bio": (
                "Ex-orbital patrol tactician recruited by Helios-Vanguard to run "
                "Station IX security. Disciplined, cool-headed, and allergic to "
                "corporate bureaucrats. Treats outsiders as threats until proven "
                "otherwise—but fiercely loyal once trust is earned."
            ),
            "portrait_key": "kira_portrait",
        },
        "tomas": {
            "name": "Tomas Reyes",
            "role": "Lead Life-Support & Reactor Engineer",
            "accent": "#7EB8E6",
            "age": "46",
            "bio": (
                "Fifteen years keeping deep-orbit relays breathing. Dry humor, "
                "grease-stained knuckles, and zero patience for executive spin. "
                "If Station IX's lungs stop working, Tomas is the man keeping "
                "everyone alive with duct tape and sheer stubbornness."
            ),
            "portrait_key": "tomas_portrait",
        },
        "hale": {
            "name": "Director Marcus Hale",
            "role": "Station Director // Helios-Vanguard Corp",
            "accent": "#E8B858",
            "age": "51",
            "bio": (
                "Impeccably composed corporate executive stationed on Hyperion-IV "
                "to oversee the Nereid-B deep-core survey. Smooth, diplomatic, and "
                "willing to redact anything—or anyone—that threatens quarterly "
                "containment objectives."
            ),
            "portrait_key": "hale_portrait",
        },
        "priya": {
            "name": "Dr. Priya Nair",
            "role": "Lead Xeno-Geologist // Nereid-B Survey",
            "accent": "#F2B84B",
            "age": "34",
            "bio": (
                "Lead deep-core geophysicist who supervised the Nereid-B ice-crust "
                "excavation. Brilliant, stubborn, and the first scientist to realize "
                "Specimen Zero wasn't inert mineral. Listed 'on surface rotation' "
                "after refusing Hale's 45 MW ring calibration."
            ),
            "portrait_key": "priya_portrait",
        },
    }

    DECK_LABELS = [
        ("obs", "DECK 01 // OBSERVATION & COMMS"),
        ("corridor", "DECK 02 // CENTRAL SPINE CORRIDOR"),
        ("medbay", "DECK 02 // INFIRMARY & BIO-LAB"),
        ("quarters", "DECK 02 // CREW QUARTERS"),
        ("mess", "DECK 03 // CREW MESS COMMONS"),
        ("reactor", "DECK 03 // REACTOR & O2 SCRUBBERS"),
        ("docking", "DECK 04 // SHUTTLE DOCKING BAY"),
        ("exec", "SUB-DECK 0 // EXECUTIVE VAULT"),
    ]
