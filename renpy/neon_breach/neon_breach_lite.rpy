# ==============================================================================
# NEON BREACH v2.0 — Drop-In Cyberpunk Ren'Py 8 GUI & Adaptive Audio Module
# Copy `NeonBreach_Pro/` into `game/` and drop this `.rpy` into `game/`.
# ==============================================================================

init -2 python:
    renpy.music.register_channel("nb_duck", mixer="music", loop=True, tight=True)

    def neon_breach_play_bgm(stem_name="01_MainMenu_NeonRain", fadein=0.4):
        main_ogg = "NeonBreach_Pro/Audio/BGM/{}_Loop.ogg".format(stem_name)
        duck_ogg = "NeonBreach_Pro/Audio/BGM_Dialogue_Layers/{}_Dialogue_Soft_Loop.ogg".format(stem_name)
        renpy.music.play(main_ogg, channel="music", loop=True, fadein=fadein, synchro_start=True)
        renpy.music.play(duck_ogg, channel="nb_duck", loop=True, fadein=fadein, synchro_start=True)
        renpy.music.set_volume(1.0, delay=0.0, channel="music")
        renpy.music.set_volume(0.0, delay=0.0, channel="nb_duck")

    def neon_breach_set_ducking(enable=True, delay=0.20):
        renpy.music.set_volume(0.0 if enable else 1.0, delay=delay, channel="music")
        renpy.music.set_volume(1.0 if enable else 0.0, delay=delay, channel="nb_duck")

init offset = 2

define config.main_menu_music = "NeonBreach_Pro/Audio/BGM/01_MainMenu_NeonRain_Loop.ogg"

style window:
    background Frame("NeonBreach_Pro/UI/Panels/vn_dialogue_box_cyber.png", 48, 48, 48, 48)
    padding (60, 44, 60, 44)
    ysize 260

style say_window is window:
    background Frame("NeonBreach_Pro/UI/Panels/vn_dialogue_box_cyber.png", 48, 48, 48, 48)
    padding (60, 44, 60, 44)
    ysize 260

style navigation_button is button:
    xsize 340

style say_dialogue:
    color "#e2fbff"

style say_label:
    color "#071019"

style namebox:
    background Frame("NeonBreach_Pro/UI/Panels/vn_nameplate_tag.png", 32, 18, 32, 18)
    padding (26, 10, 26, 10)

style choice_button:
    idle_background Frame("NeonBreach_Pro/UI/Panels/vn_choice_normal.png", 44, 28, 44, 28)
    hover_background Frame("NeonBreach_Pro/UI/Panels/vn_choice_hover.png", 44, 28, 44, 28)
    padding (36, 18, 36, 18)
    xsize 780
    hover_sound "NeonBreach_Pro/Audio/SFX/01_ui_hover_tick.wav"
    activate_sound "NeonBreach_Pro/Audio/SFX/02_ui_click_confirm.wav"

style choice_button_text:
    idle_color "#d8f8ff"
    hover_color "#ffffff"

style button:
    idle_background Frame("NeonBreach_Pro/UI/Buttons/btn_cyan_normal.png", 44, 34, 44, 34)
    hover_background Frame("NeonBreach_Pro/UI/Buttons/btn_cyan_hover.png", 44, 34, 44, 34)
    selected_background Frame("NeonBreach_Pro/UI/Buttons/btn_cyan_pressed.png", 44, 34, 44, 34)
    insensitive_background Frame("NeonBreach_Pro/UI/Buttons/btn_cyan_disabled.png", 44, 34, 44, 34)
    padding (30, 14, 30, 14)
    hover_sound "NeonBreach_Pro/Audio/SFX/01_ui_hover_tick.wav"
    activate_sound "NeonBreach_Pro/Audio/SFX/02_ui_click_confirm.wav"

style slider:
    ysize 36
    left_bar Frame("NeonBreach_Pro/UI/Controls/slider_fill_cyan.png", 16, 10, 16, 10)
    right_bar Frame("NeonBreach_Pro/UI/Controls/slider_track.png", 16, 10, 16, 10)
    thumb "NeonBreach_Pro/UI/Controls/slider_knob.png"
    hover_sound "NeonBreach_Pro/Audio/SFX/07_ui_slider_step.wav"

screen cyber_mission_hud(sector="NODE // 09", credits=1850, integrity=92):
    zorder 50
    frame:
        xpos 28
        ypos 22
        xsize 420
        ysize 84
        background Frame("NeonBreach_Pro/UI/Panels/toast_banner.png", 36, 24, 36, 24)
        padding (26, 14, 26, 14)
        hbox:
            xfill True
            yalign 0.5
            text "[sector]  HP [integrity]%" color "#00f0ff" size 20 bold True
            text "CR [credits]" color "#ffb41e" size 20 bold True xalign 1.0
