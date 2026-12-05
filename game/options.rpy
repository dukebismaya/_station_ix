## This file contains options that can be changed to customize your game.
##
## Lines beginning with two '#' marks are comments, and you shouldn't uncomment
## them. Lines beginning with a single '#' mark are commented-out code, and you
## may want to uncomment them when appropriate.


## Basics ######################################################################

## A human-readable name of the game. This is used to set the default window
## title, and shows up in the interface and error reports.
##
## The _() surrounding the string marks it as eligible for translation.

define config.name = _("STATION IX")


## Determines if the title given above is shown on the main menu screen. Set
## this to False to hide the title.

define gui.show_name = True


## The version of the game.

define config.version = "EPISODE 01–02 // v1.0"


## Text that is placed on the game's about screen. Place the text between the
## triple-quotes, and leave a blank line between paragraphs.

define gui.about = _p("""
STATION IX — A Deep-Space Sci-Fi Thriller & Romance Visual Novel.

Set aboard Orbital Relay Station IX above the storm-banded gas giant Hyperion-IV.
72 hours of blackout. Failing oxygen. Two unforgettable allies. One buried secret beneath the ice of Nereid-B.
""")


## A short name for the game used for executables and directories in the built
## distribution. This must be ASCII-only, and must not contain spaces, colons,
## or semicolons.

define build.name = "StationIX"
define build.directory_name = "StationIX-1.0"
define build.executable_name = "StationIX"
define build.include_old_themes = False


## Sounds and music ############################################################

## These three variables control, among other things, which mixers are shown
## to the player by default. Setting one of these to False will hide the
## appropriate mixer.

define config.has_sound = True
define config.has_music = True
define config.has_voice = True


## To allow the user to play a test sound on the sound or voice channel,
## uncomment a line below and use it to set a sample sound to play.

define config.sample_sound = "audio/sfx/ui_click.wav"
# define config.sample_voice = "sample-voice.ogg"


## Uncomment the following line to set an audio file that will be played while
## the player is at the main menu. This file will continue playing into the
## game, until it is stopped or another file is played.

define config.main_menu_music = "audio/bgm/bgm_main_menu.mp3"


## Transitions #################################################################
##
## These variables set transitions that are used when certain events occur.
## Each variable should be set to a transition, or None to indicate that no
## transition should be used.

## Entering or exiting the game menu.
## (Overridden with custom orbital glitch-shutter transitions in shaders_3d.rpy)

define config.enter_transition = Dissolve(0.24)
define config.exit_transition = Dissolve(0.18)


## Between screens of the game menu.

define config.intra_transition = Dissolve(0.14)


## Starting a game from the main menu or returning to main menu.
## (config.main_game_transition is set to menu_to_game_warp in shaders_3d.rpy)

define config.game_main_transition = Fade(0.28, 0.10, 0.34, color="#04080F")


## A transition that is used after a game has been loaded.

define config.after_load_transition = Dissolve(0.32)


## Used when entering the main menu after the game has ended.

define config.end_game_transition = Fade(0.35, 0.15, 0.45, color="#04080F")

## Smooth crossfade when characters switch expressions during dialogue.

define config.say_attribute_transition = Dissolve(0.18)
define config.say_attribute_transition_layer = "master"


## A variable to set the transition used when the game starts does not exist.
## Instead, use a with statement after showing the initial scene.


## Window management ###########################################################
##
## This controls when the dialogue window is displayed. If "show", it is always
## displayed. If "hide", it is only displayed when dialogue is present. If
## "auto", the window is hidden before scene statements and shown again once
## dialogue is displayed.
##
## After the game has started, this can be changed with the "window show",
## "window hide", and "window auto" statements.

define config.window = "auto"


## Transitions used to show and hide the dialogue window

define config.window_show_transition = Dissolve(0.18)
define config.window_hide_transition = Dissolve(0.16)


## Preference defaults #########################################################

## Controls the default text speed. The default, 0, is infinite, while any other
## number is the number of characters per second to type out.

default preferences.text_cps = 99


## The default auto-forward delay. Larger numbers lead to longer waits, with 0
## to 30 being the valid range.

default preferences.afm_time = 15

## Launch in Fullscreen Immersion by default.
default preferences.fullscreen = True

## GPU / VRAM Performance Tuning (prevents texture thrashing on 256 MB integrated GPUs)
define config.image_cache_size_mb = 180
define config.predict_statements = 16


## Save directory ##############################################################
##
## Controls the platform-specific place Ren'Py will place the save files for
## this game. The save files will be placed in:
##
## Windows: %APPDATA\RenPy\<config.save_directory>
##
## Macintosh: $HOME/Library/RenPy/<config.save_directory>
##
## Linux: $HOME/.renpy/<config.save_directory>
##
## This generally should not be changed, and if it is, should always be a
## literal string, not an expression.

define config.save_directory = "_station_ix-1796216929"


## Icon ########################################################################
##
## The icon displayed on the taskbar or dock.

define config.window_icon = "gui/window_icon.png"


## Build configuration #########################################################
##
## This section controls how Ren'Py turns your project into distribution files.

init python:

    ## ========================================================================
    ## PRODUCTION BUILD & ARCHIVE PACKAGING RULES (FIRST MATCH WINS)
    ## * Excludes all raw .rpy source scripts (ships compiled .rpyc in scripts.rpa)
    ## * Excludes dev/raw/log folders (raw_sprites, raw_videos_backup, tools, logs)
    ## * Keeps presplash & window_icon loose in 'all' (loaded before RPA mount)
    ## * Splits assets into clean modular archives: scripts, images, audio, videos
    ## ========================================================================

    ## 1. Declare modular production .rpa archives
    build.archive("scripts", "all")
    build.archive("images", "all")
    build.archive("audio", "all")
    build.archive("videos", "all")

    ## 2. Strictly EXCLUDE source scripts, caches, saves, logs, and dev folders
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**.tmp', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('**/__pycache__/**', None)
    build.classify('**.pyc', None)
    build.classify('**.pyo', None)
    build.classify('log.txt', None)
    build.classify('traceback.txt', None)
    build.classify('errors.txt', None)
    build.classify('raw_sprites/**', None)
    build.classify('raw_videos_backup/**', None)
    build.classify('tools/**', None)
    build.classify('website_kit/**', None)
    build.classify('writer_draft/**', None)
    build.classify('game/cache/**', None)
    build.classify('game/saves/**', None)
    build.classify('game/**.rpy', None)
    build.classify('game/**.rpym', None)
    build.classify('game/**.rpyb', None)

    ## 3. Keep presplash & window icon UNARCHIVED (read by OS / boot before .rpa mount!)
    build.classify('game/presplash*.png', 'all')
    build.classify('game/gui/window_icon.png', 'all')

    ## 4. Pack compiled bytecode & production assets into modular .rpa archives
    build.classify('game/**.rpyc', 'scripts')
    build.classify('game/**.rpymc', 'scripts')
    build.classify('game/images/**', 'images')
    build.classify('game/gui/**', 'images')
    build.classify('game/audio/**', 'audio')
    build.classify('game/fonts/**', 'audio')
    build.classify('game/videos/**', 'videos')

    ## Files matching documentation patterns are duplicated in a mac app build,
    ## so they appear in both the app and the zip file.

    build.documentation('*.html')
    build.documentation('README*.txt')


## A Google Play license key is required to perform in-app purchases. It can be
## found in the Google Play developer console, under "Monetize" > "Monetization
## Setup" > "Licensing".

# define build.google_play_key = "..."


## The username and project name associated with an itch.io project, separated
## by a slash.

# define build.itch_project = "renpytom/test-project"
