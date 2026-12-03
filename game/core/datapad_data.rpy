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
    }

    DECK_LABELS = [
        ("obs", "DECK 01 // OBSERVATION & COMMS"),
        ("corridor", "DECK 02 // CENTRAL SPINE CORRIDOR"),
        ("medbay", "DECK 02 // INFIRMARY & BIO-LAB"),
        ("mess", "DECK 03 // CREW MESS COMMONS"),
        ("reactor", "DECK 03 // REACTOR & O2 SCRUBBERS"),
        ("exec", "SUB-DECK 0 // EXECUTIVE VAULT"),
    ]
