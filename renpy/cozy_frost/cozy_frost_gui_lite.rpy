# ==============================================================================
# COZY FROST v1.1 — Crash-Free Ren'Py 8 Drop-In GUI & Adaptive Audio Module
# Usage:
#   1. Copy the `CozyFrost_Lite_Free/` folder into your project's `game/` directory.
#   2. Copy this file (`cozy_frost_gui.rpy`) into `game/`.
#   3. Launch your project in Ren'Py 8 — styles & UI sounds apply automatically!
#   4. Optional HUD & 0.00ms Dialogue Ducking:
#        show screen cozy_frost_hud(day_text="SPRING 14", coins=420)
#        $ cozy_frost_play_bgm("01_Morning_Matcha_Cafe")
#        $ cozy_frost_set_ducking(True)   # Smoothly switches to 1.8kHz soft stem!
# ==============================================================================

init -2 python:
    renpy.music.register_channel("cf_duck", mixer="music", loop=True, tight=True)

    def cozy_frost_play_bgm(stem_name="01_Morning_Matcha_Cafe", fadein=0.5):
        main_ogg = "CozyFrost_Lite_Free/Audio/BGM/{}_Loop.ogg".format(stem_name)
        duck_ogg = "CozyFrost_Lite_Free/Audio/BGM_Dialogue_Layers/{}_Dialogue_Soft_Loop.ogg".format(stem_name)
        renpy.music.play(main_ogg, channel="music", loop=True, fadein=fadein, synchro_start=True)
        renpy.music.play(duck_ogg, channel="cf_duck", loop=True, fadein=fadein, synchro_start=True)
        renpy.music.set_volume(1.0, delay=0.0, channel="music")
        renpy.music.set_volume(0.0, delay=0.0, channel="cf_duck")

    def cozy_frost_set_ducking(enable=True, delay=0.22):
        if enable:
            renpy.music.set_volume(0.0, delay=delay, channel="music")
            renpy.music.set_volume(1.0, delay=delay, channel="cf_duck")
        else:
            renpy.music.set_volume(1.0, delay=delay, channel="music")
            renpy.music.set_volume(0.0, delay=delay, channel="cf_duck")

init offset = 2

define config.main_menu_music = "CozyFrost_Lite_Free/Audio/BGM/01_Morning_Matcha_Cafe_Loop.ogg"

# Dialogue Window & Speaker Namebox (Overrides both `window` and Ren'Py 8 `say_window`!)
style window:
    background Frame("CozyFrost_Lite_Free/UI/Panels/vn_dialogue_box_frosted.png", 56, 56, 56, 56)
    padding (64, 46, 64, 46)
    ysize 260

style say_window is window:
    background Frame("CozyFrost_Lite_Free/UI/Panels/vn_dialogue_box_frosted.png", 56, 56, 56, 56)
    padding (64, 46, 64, 46)
    ysize 260

style say_dialogue:
    color "#543b2e"

style say_label:
    color "#ffffff"

style namebox:
    background Frame("CozyFrost_Lite_Free/UI/Panels/vn_nameplate_tag.png", 36, 20, 36, 20)
    padding (28, 10, 28, 10)

# Branching Choice Menu Buttons
style choice_button:
    idle_background Frame("CozyFrost_Lite_Free/UI/Panels/vn_choice_normal.png", 44, 32, 44, 32)
    hover_background Frame("CozyFrost_Lite_Free/UI/Panels/vn_choice_hover.png", 44, 32, 44, 32)
    padding (36, 18, 36, 18)
    xsize 760
    hover_sound "CozyFrost_Lite_Free/Audio/SFX/02_ui_hover_wood.wav"
    activate_sound "CozyFrost_Lite_Free/Audio/SFX/01_ui_pop_soft.wav"

style choice_button_text:
    idle_color "#5c4336"
    hover_color "#365431"

# Standard & Navigation Buttons (Swap `matcha` -> `cream` or `peach` anytime)
style button:
    idle_background Frame("CozyFrost_Lite_Free/UI/Buttons/btn_matcha_normal.png", 48, 40, 48, 46)
    hover_background Frame("CozyFrost_Lite_Free/UI/Buttons/btn_matcha_hover.png", 48, 40, 48, 46)
    selected_background Frame("CozyFrost_Lite_Free/UI/Buttons/btn_matcha_pressed.png", 48, 40, 48, 46)
    insensitive_background Frame("CozyFrost_Lite_Free/UI/Buttons/btn_matcha_disabled.png", 48, 40, 48, 46)
    padding (32, 16, 32, 18)
    hover_sound "CozyFrost_Lite_Free/Audio/SFX/02_ui_hover_wood.wav"
    activate_sound "CozyFrost_Lite_Free/Audio/SFX/01_ui_pop_soft.wav"

style button_text:
    idle_color "#4e382c"
    hover_color "#2e5229"
    selected_color "#c46652"
    insensitive_color "#9b8d84"

# Preference Sliders & Progress Bars
style slider:
    ysize 36
    left_bar Frame("CozyFrost_Lite_Free/UI/Controls/slider_fill_matcha.png", 16, 12, 16, 12)
    right_bar Frame("CozyFrost_Lite_Free/UI/Controls/slider_track.png", 16, 12, 16, 12)
    thumb "CozyFrost_Lite_Free/UI/Controls/slider_knob.png"
    hover_sound "CozyFrost_Lite_Free/Audio/SFX/07_ui_slider_tick.wav"

style bar:
    ysize 36
    left_bar Frame("CozyFrost_Lite_Free/UI/Controls/bar_fill_matcha.png", 20, 14, 20, 14)
    right_bar Frame("CozyFrost_Lite_Free/UI/Controls/bar_frame.png", 24, 16, 24, 16)

# Optional Ready-to-Use Cozy Top HUD Screen
screen cozy_frost_hud(day_text="DAY 12", coins=240, duck_active=False):
    zorder 50
    frame:
        xpos 28
        ypos 22
        xsize 340
        ysize 78
        background Frame("CozyFrost_Lite_Free/UI/Panels/cozy_hud_pill.png", 36, 20, 36, 20)
        padding (28, 14, 28, 14)
        hbox:
            xfill True
            yalign 0.5
            text "[day_text]" color "#5a4033" size 22 bold True
            text "[coins] G" color "#9c5b25" size 22 bold True xalign 1.0
