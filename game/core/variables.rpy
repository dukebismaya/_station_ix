## ============================================================================
## STATION IX — Core Game State, Metrics & Helper Functions
## ============================================================================

## Player Identity
default player_name = "Alex"
default player_surname = "Mercer"

## Station Telemetry & HUD State
default hud_visible = False
default alert_mode = False
default station_o2 = 96
default crew_morale = 74
default blackout_active = False
default blackout_hours = 72
default blackout_minutes = 0
default current_location = "OBSERVATION DECK // SECTOR 01"
default current_episode = 1
default current_speaker_tag = None
default current_speaker_accent = "#00E5C3"

## Relationship & Trust Trackers
default elena_affinity = 0
default kira_affinity = 0
default hale_suspicion = 0
default tomas_trust = 0

## Episode 1 Story & Branching Flags
default flag_scrubber_evidence = False
default flag_scrubber_fast_patch = False
default flag_kira_respected = False
default flag_elena_confided = False
default flag_found_relay_override = False
default flag_ep1_night_route = ""

## Interactive Station Datapad State
default unlocked_logs = ["log_welcome_brief"]
default unread_logs = ["log_welcome_brief"]
default datapad_tab = "logs"
default selected_log_id = "log_welcome_brief"
default selected_dossier_id = "elena"

default deck_status = {
    "obs": "NOMINAL",
    "corridor": "NOMINAL",
    "medbay": "NOMINAL",
    "reactor": "NOMINAL",
    "mess": "NOMINAL",
    "exec": "RESTRICTED",
}

## Toast Notification State
default toast_message = ""
default toast_accent = "#00E5C3"

init python:
    def get_blackout_str():
        if not store.blackout_active:
            return "LINK: EARTH-RELAY OK"
        return "BLACKOUT // T-{:02d}:{:02d}".format(
            max(0, int(store.blackout_hours)),
            max(0, int(store.blackout_minutes))
        )

    def set_blackout_time(hours, minutes=0):
        store.blackout_active = True
        store.blackout_hours = max(0, int(hours))
        store.blackout_minutes = max(0, int(minutes))

    def set_location(loc_name):
        store.current_location = loc_name.upper()

    def set_deck_status(deck_key, status_text):
        store.deck_status = dict(store.deck_status)
        store.deck_status[deck_key] = status_text.upper()

    def show_toast(msg, accent="#00E5C3"):
        store.toast_message = msg
        store.toast_accent = accent
        renpy.show_screen("sci_fi_toast")

    def unlock_log(log_id, notify=True):
        if log_id not in store.unlocked_logs:
            store.unlocked_logs = list(store.unlocked_logs) + [log_id]
        if log_id not in store.unread_logs:
            store.unread_logs = list(store.unread_logs) + [log_id]
        store.selected_log_id = log_id
        if notify:
            title = LOGS_DB.get(log_id, {}).get("title", "New Data Entry")
            show_toast("DATAPAD UPDATED // " + title, "#00E5C3")
            if renpy.loadable("audio/sfx/datapad_ping.wav"):
                renpy.sound.play("audio/sfx/datapad_ping.wav")

    def mark_log_read(log_id):
        if log_id in store.unread_logs:
            store.unread_logs = [x for x in store.unread_logs if x != log_id]

    def unread_count():
        return len(store.unread_logs)

    def adjust_o2(delta):
        store.station_o2 = max(0, min(100, store.station_o2 + delta))
        sign = "+" if delta > 0 else ""
        accent = "#00E5C3" if delta > 0 else "#FF3B5C"
        show_toast("O2 RESERVES {}{}% ({}%)".format(sign, delta, store.station_o2), accent)

    def adjust_morale(delta):
        store.crew_morale = max(0, min(100, store.crew_morale + delta))
        sign = "+" if delta > 0 else ""
        accent = "#00E5C3" if delta > 0 else "#FFB020"
        show_toast("CREW MORALE {}{}%".format(sign, delta), accent)

    def adjust_affinity(who, delta):
        if who == "elena":
            store.elena_affinity += delta
            if delta > 0:
                show_toast("DR. ELENA VANCE // TRUST +{}".format(delta), "#4CE8D0")
        elif who == "kira":
            store.kira_affinity += delta
            if delta > 0:
                show_toast("KIRA SOLIS // RESPECT +{}".format(delta), "#FF7B6B")
            elif delta < 0:
                show_toast("KIRA SOLIS // GUARD RAISED", "#FFB020")
        elif who == "tomas":
            store.tomas_trust += delta
            if delta > 0:
                show_toast("TOMAS REYES // TRUST +{}".format(delta), "#7EB8E6")
        elif who == "hale":
            store.hale_suspicion += delta
            if delta > 0:
                show_toast("DIRECTOR HALE // SUSPICION INCREASED", "#E8B858")

    def o2_status_color():
        if store.station_o2 <= 35:
            return "#FF3B5C"
        elif store.station_o2 <= 65:
            return "#FFB020"
        return "#00E5C3"

    def morale_status_color():
        if store.crew_morale <= 35:
            return "#FF3B5C"
        elif store.crew_morale <= 60:
            return "#FFB020"
        return "#68D8FF"

    def relationship_tier(score, kind="elena"):
        if kind == "elena":
            if score >= 5:
                return "DEEP CONFIDANT"
            elif score >= 3:
                return "WARM TRUST"
            elif score >= 1:
                return "RELIABLE ALLY"
            return "PROFESSIONAL"
        elif kind == "kira":
            if score >= 5:
                return "FIERCE ALLY"
            elif score >= 3:
                return "EARNED RESPECT"
            elif score >= 1:
                return "CAUTIOUS TRUCE"
            return "HOSTILE WATCH"
        elif kind == "tomas":
            if score >= 2:
                return "SOLIDARITY"
            elif score >= 1:
                return "RESPECTED"
            return "SKEPTICAL"
        else:
            if score >= 3:
                return "HIGH ALERT"
            elif score >= 1:
                return "WATCHING CLOSELY"
            return "CORDIAL FACADE"
