# ==============================================================================
# LOST SIGNAL VHS v1.0 — 100% Zero-AI Drop-In Ren'Py 8 GUI & Adaptive Audio Kit
# Usage: Drop `LostSignalVHS_Pro/` + this `.rpy` file into your project's `game/` folder!
# ==============================================================================

init -2 python:
    renpy.music.register_channel("lostsignalvhs_duck", mixer="music", loop=True, tight=True)

    def lostsignalvhs_play_bgm(stem_name="01_BlueScreen_12AM_Hum", fadein=0.4):
        main_ogg = "LostSignalVHS_Pro/Audio/BGM/{}_Loop.ogg".format(stem_name)
        duck_ogg = "LostSignalVHS_Pro/Audio/BGM_Dialogue_Layers/{}_Dialogue_Soft_Loop.ogg".format(stem_name)
        renpy.music.play(main_ogg, channel="music", loop=True, fadein=fadein, synchro_start=True)
        renpy.music.play(duck_ogg, channel="lostsignalvhs_duck", loop=True, fadein=fadein, synchro_start=True)
        renpy.music.set_volume(1.0, delay=0.0, channel="music")
        renpy.music.set_volume(0.0, delay=0.0, channel="lostsignalvhs_duck")

    def lostsignalvhs_set_ducking(enable=True, delay=0.22):
        renpy.music.set_volume(0.0 if enable else 1.0, delay=delay, channel="music")
        renpy.music.set_volume(1.0 if enable else 0.0, delay=delay, channel="lostsignalvhs_duck")

init offset = 2

define config.main_menu_music = "LostSignalVHS_Pro/Audio/BGM/01_BlueScreen_12AM_Hum_Loop.ogg"

style window:
    background Frame("LostSignalVHS_Pro/UI/Panels/vn_dialogue_box.png", 48, 48, 48, 48)
    padding (62, 44, 62, 44)
    ysize 260

style say_window is window:
    background Frame("LostSignalVHS_Pro/UI/Panels/vn_dialogue_box.png", 48, 48, 48, 48)
    padding (62, 44, 62, 44)
    ysize 260

style navigation_button is button:
    xsize 340

style say_dialogue:
    color "#d8ffe8"

style say_label:
    color "#52ff9a"

style namebox:
    background Frame("LostSignalVHS_Pro/UI/Panels/vn_nameplate_tag.png", 34, 18, 34, 18)
    padding (26, 10, 26, 10)

style choice_button:
    idle_background Frame("LostSignalVHS_Pro/UI/Panels/vn_choice_normal.png", 44, 28, 44, 28)
    hover_background Frame("LostSignalVHS_Pro/UI/Panels/vn_choice_hover.png", 44, 28, 44, 28)
    padding (36, 18, 36, 18)
    xsize 780
    hover_sound "LostSignalVHS_Pro/Audio/SFX/02_crt_static_hover.wav"
    activate_sound "LostSignalVHS_Pro/Audio/SFX/01_vcr_button_clack.wav"

style choice_button_text:
    idle_color "#d8ffe8"
    hover_color "#52ff9a"

style button:
    idle_background Frame("LostSignalVHS_Pro/UI/Buttons/btn_phosphor_normal.png", 44, 34, 44, 34)
    hover_background Frame("LostSignalVHS_Pro/UI/Buttons/btn_phosphor_hover.png", 44, 34, 44, 34)
    selected_background Frame("LostSignalVHS_Pro/UI/Buttons/btn_phosphor_pressed.png", 44, 34, 44, 34)
    insensitive_background Frame("LostSignalVHS_Pro/UI/Buttons/btn_phosphor_disabled.png", 44, 34, 44, 34)
    padding (30, 14, 30, 14)
    hover_sound "LostSignalVHS_Pro/Audio/SFX/02_crt_static_hover.wav"
    activate_sound "LostSignalVHS_Pro/Audio/SFX/01_vcr_button_clack.wav"

style slider:
    ysize 36
    left_bar Frame("LostSignalVHS_Pro/UI/Controls/slider_fill_phosphor.png", 16, 10, 16, 10)
    right_bar Frame("LostSignalVHS_Pro/UI/Controls/slider_track.png", 16, 10, 16, 10)
    thumb "LostSignalVHS_Pro/UI/Controls/slider_knob.png"
    hover_sound "LostSignalVHS_Pro/Audio/SFX/07_tracking_dial.wav"

default vhs_osd_mode = "REC ●"
default vhs_tape_date = "NOV. 28 1994"
default vhs_tape_code = "SP 00:14:09"

screen vhs_camcorder_osd(mode=None, tape_date=None, tape_code=None):
    zorder 55
    $ _m = mode if mode is not None else vhs_osd_mode
    $ _d = tape_date if tape_date is not None else vhs_tape_date
    $ _c = tape_code if tape_code is not None else vhs_tape_code
    frame:
        xpos 32
        ypos 24
        xsize 460
        ysize 82
        background Frame("LostSignalVHS_Pro/UI/Panels/cozy_hud_pill.png", 24, 18, 24, 18)
        padding (24, 14, 24, 14)
        hbox:
            xfill True
            yalign 0.5
            text "[_m]  [_c]" color "#52ff9a" size 21 bold True
            text "[_d]" color "#ffb030" size 19 bold True xalign 1.0

screen vhs_evidence_dossier(case_id="CASE #94-11B", subject="SUB-LEVEL CORRIDOR B", notes=[]):
    modal True
    zorder 90
    add Solid("#020805cc")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 760
        ysize 620
        background Frame("LostSignalVHS_Pro/UI/Panels/modal_settings_window.png", 36, 48, 36, 36)
        padding (38, 32, 38, 32)
        vbox:
            spacing 14
            xfill True
            hbox:
                xfill True
                text "[case_id] // [subject]" color "#52ff9a" size 24 bold True
                text "TOP SECRET" color "#ff4c54" size 18 bold True xalign 1.0
            viewport:
                ysize 430
                mousewheel True
                draggable True
                vbox:
                    spacing 10
                    for entry in notes:
                        text "▸ [entry]" color "#d8ffe8" size 19
            textbutton "EJECT DOSSIER [RETURN]":
                xalign 0.5
                activate_sound "LostSignalVHS_Pro/Audio/SFX/04_tape_eject_back.wav"
                action Return(True)

