# ==============================================================================
# OBSIDIAN RELIC v1.0 — 100% Zero-AI Drop-In Ren'Py 8 GUI & Adaptive Audio Kit
# Usage: Drop `ObsidianRelic_Pro/` + this `.rpy` file into your project's `game/` folder!
# ==============================================================================

init -2 python:
    renpy.music.register_channel("obsidianrelic_duck", mixer="music", loop=True, tight=True)

    def obsidianrelic_play_bgm(stem_name="01_Ashen_Cathedral_Vigil", fadein=0.4):
        main_ogg = "ObsidianRelic_Pro/Audio/BGM/{}_Loop.ogg".format(stem_name)
        duck_ogg = "ObsidianRelic_Pro/Audio/BGM_Dialogue_Layers/{}_Dialogue_Soft_Loop.ogg".format(stem_name)
        renpy.music.play(main_ogg, channel="music", loop=True, fadein=fadein, synchro_start=True)
        renpy.music.play(duck_ogg, channel="obsidianrelic_duck", loop=True, fadein=fadein, synchro_start=True)
        renpy.music.set_volume(1.0, delay=0.0, channel="music")
        renpy.music.set_volume(0.0, delay=0.0, channel="obsidianrelic_duck")

    def obsidianrelic_set_ducking(enable=True, delay=0.22):
        renpy.music.set_volume(0.0 if enable else 1.0, delay=delay, channel="music")
        renpy.music.set_volume(1.0 if enable else 0.0, delay=delay, channel="obsidianrelic_duck")

init offset = 2

define config.main_menu_music = "ObsidianRelic_Pro/Audio/BGM/01_Ashen_Cathedral_Vigil_Loop.ogg"

style window:
    background Frame("ObsidianRelic_Pro/UI/Panels/vn_dialogue_box.png", 48, 48, 48, 48)
    padding (62, 44, 62, 44)
    ysize 260

style say_window is window:
    background Frame("ObsidianRelic_Pro/UI/Panels/vn_dialogue_box.png", 48, 48, 48, 48)
    padding (62, 44, 62, 44)
    ysize 260

style navigation_button is button:
    xsize 340

style say_dialogue:
    color "#efe4d2"

style say_label:
    color "#e0a958"

style namebox:
    background Frame("ObsidianRelic_Pro/UI/Panels/vn_nameplate_tag.png", 34, 18, 34, 18)
    padding (26, 10, 26, 10)

style choice_button:
    idle_background Frame("ObsidianRelic_Pro/UI/Panels/vn_choice_normal.png", 44, 28, 44, 28)
    hover_background Frame("ObsidianRelic_Pro/UI/Panels/vn_choice_hover.png", 44, 28, 44, 28)
    padding (36, 18, 36, 18)
    xsize 780
    hover_sound "ObsidianRelic_Pro/Audio/SFX/02_parchment_hover.wav"
    activate_sound "ObsidianRelic_Pro/Audio/SFX/01_iron_click.wav"

style choice_button_text:
    idle_color "#efe4d2"
    hover_color "#e0a958"

style button:
    idle_background Frame("ObsidianRelic_Pro/UI/Buttons/btn_crimson_normal.png", 44, 34, 44, 34)
    hover_background Frame("ObsidianRelic_Pro/UI/Buttons/btn_crimson_hover.png", 44, 34, 44, 34)
    selected_background Frame("ObsidianRelic_Pro/UI/Buttons/btn_crimson_pressed.png", 44, 34, 44, 34)
    insensitive_background Frame("ObsidianRelic_Pro/UI/Buttons/btn_crimson_disabled.png", 44, 34, 44, 34)
    padding (30, 14, 30, 14)
    hover_sound "ObsidianRelic_Pro/Audio/SFX/02_parchment_hover.wav"
    activate_sound "ObsidianRelic_Pro/Audio/SFX/01_iron_click.wav"

style slider:
    ysize 36
    left_bar Frame("ObsidianRelic_Pro/UI/Controls/slider_fill_crimson.png", 16, 10, 16, 10)
    right_bar Frame("ObsidianRelic_Pro/UI/Controls/slider_track.png", 16, 10, 16, 10)
    thumb "ObsidianRelic_Pro/UI/Controls/slider_knob.png"
    hover_sound "ObsidianRelic_Pro/Audio/SFX/07_chain_slider.wav"

screen obsidian_relic_hud(oath_title="ASHEN SANCTUM", souls=1480, hp=86, max_hp=100):
    zorder 50
    frame:
        xpos 28
        ypos 22
        xsize 460
        ysize 84
        background Frame("ObsidianRelic_Pro/UI/Panels/cozy_hud_pill.png", 36, 24, 36, 24)
        padding (28, 14, 28, 14)
        hbox:
            xfill True
            yalign 0.5
            text "[oath_title] • HP [hp]/[max_hp]" color "#efe4d2" size 20 bold True
            text "✦ [souls]" color "#e0a958" size 20 bold True xalign 1.0

