# ==============================================================================
# HEARTLINE OS v1.0 — 100% Zero-AI Drop-In Ren'Py 8 GUI & Adaptive Audio Kit
# Usage: Drop `HeartlineOS_Lite_Free/` + this `.rpy` file into your project's `game/` folder!
# ==============================================================================

init -2 python:
    renpy.music.register_channel("heartlineos_duck", mixer="music", loop=True, tight=True)

    def heartlineos_play_bgm(stem_name="01_Rooftop_Bell_Sunset", fadein=0.4):
        main_ogg = "HeartlineOS_Lite_Free/Audio/BGM/{}_Loop.ogg".format(stem_name)
        duck_ogg = "HeartlineOS_Lite_Free/Audio/BGM_Dialogue_Layers/{}_Dialogue_Soft_Loop.ogg".format(stem_name)
        renpy.music.play(main_ogg, channel="music", loop=True, fadein=fadein, synchro_start=True)
        renpy.music.play(duck_ogg, channel="heartlineos_duck", loop=True, fadein=fadein, synchro_start=True)
        renpy.music.set_volume(1.0, delay=0.0, channel="music")
        renpy.music.set_volume(0.0, delay=0.0, channel="heartlineos_duck")

    def heartlineos_set_ducking(enable=True, delay=0.22):
        renpy.music.set_volume(0.0 if enable else 1.0, delay=delay, channel="music")
        renpy.music.set_volume(1.0 if enable else 0.0, delay=delay, channel="heartlineos_duck")

init offset = 2

define config.main_menu_music = "HeartlineOS_Lite_Free/Audio/BGM/01_Rooftop_Bell_Sunset_Loop.ogg"

style window:
    background Frame("HeartlineOS_Lite_Free/UI/Panels/vn_dialogue_box.png", 48, 48, 48, 48)
    padding (62, 44, 62, 44)
    ysize 260

style say_window is window:
    background Frame("HeartlineOS_Lite_Free/UI/Panels/vn_dialogue_box.png", 48, 48, 48, 48)
    padding (62, 44, 62, 44)
    ysize 260

style navigation_button is button:
    xsize 340

style say_dialogue:
    color "#4a334d"

style say_label:
    color "#e85d88"

style namebox:
    background Frame("HeartlineOS_Lite_Free/UI/Panels/vn_nameplate_tag.png", 34, 18, 34, 18)
    padding (26, 10, 26, 10)

style choice_button:
    idle_background Frame("HeartlineOS_Lite_Free/UI/Panels/vn_choice_normal.png", 44, 28, 44, 28)
    hover_background Frame("HeartlineOS_Lite_Free/UI/Panels/vn_choice_hover.png", 44, 28, 44, 28)
    padding (36, 18, 36, 18)
    xsize 780
    hover_sound "HeartlineOS_Lite_Free/Audio/SFX/02_glass_hover_tap.wav"
    activate_sound "HeartlineOS_Lite_Free/Audio/SFX/01_bubble_pop_soft.wav"

style choice_button_text:
    idle_color "#4a334d"
    hover_color "#e85d88"

style button:
    idle_background Frame("HeartlineOS_Lite_Free/UI/Buttons/btn_strawberry_normal.png", 44, 34, 44, 34)
    hover_background Frame("HeartlineOS_Lite_Free/UI/Buttons/btn_strawberry_hover.png", 44, 34, 44, 34)
    selected_background Frame("HeartlineOS_Lite_Free/UI/Buttons/btn_strawberry_pressed.png", 44, 34, 44, 34)
    insensitive_background Frame("HeartlineOS_Lite_Free/UI/Buttons/btn_strawberry_disabled.png", 44, 34, 44, 34)
    padding (30, 14, 30, 14)
    hover_sound "HeartlineOS_Lite_Free/Audio/SFX/02_glass_hover_tap.wav"
    activate_sound "HeartlineOS_Lite_Free/Audio/SFX/01_bubble_pop_soft.wav"

style slider:
    ysize 36
    left_bar Frame("HeartlineOS_Lite_Free/UI/Controls/slider_fill_strawberry.png", 16, 10, 16, 10)
    right_bar Frame("HeartlineOS_Lite_Free/UI/Controls/slider_track.png", 16, 10, 16, 10)
    thumb "HeartlineOS_Lite_Free/UI/Controls/slider_knob.png"
    hover_sound "HeartlineOS_Lite_Free/Audio/SFX/07_dial_tick_sweet.wav"

# ==============================================================================
# HEARTLINE OS — Complete Interactive Smartphone Messenger, Reply Choices,
# Social Feed Post & Affection Toast System for Ren'Py 8!
# Example in script.rpy:
#   $ chat_log = [
#       ("them", "Are you free after architecture lab?"),
#       ("me", "Just packing up! Meet on the rooftop?"),
#   ]
#   $ replies = [
#       ("Bring strawberry milk! (+5 ♥)", "strawberry"),
#       ("See you in 5 mins!", "quick"),
#   ]
#   call screen heartline_phone_chat("REN", "Online • Rooftop", 84, chat_log, replies)
#   if _return == "strawberry":
#       show screen heartline_affection_toast("REN", "+5 ♥")
# ==============================================================================
screen heartline_phone_chat(contact_name="REN", status_text="Online", affection=80, messages=[], reply_choices=None):
    modal True
    zorder 90
    add Solid("#1e1424aa")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 540
        ysize 900
        background Frame("HeartlineOS_Lite_Free/UI/Panels/modal_settings_window.png", 48, 96, 48, 48)
        padding (34, 28, 34, 28)
        vbox:
            spacing 12
            xfill True
            hbox:
                xfill True
                vbox:
                    text "[contact_name]" color "#4a334d" size 26 bold True
                    text "[status_text]" color "#e85d88" size 15
                vbox:
                    xalign 1.0
                    text "♥ [affection]%" color "#e85d88" size 20 bold True xalign 1.0
                    bar value StaticValue(affection, 100) xsize 140 ysize 16
            viewport:
                ysize (520 if reply_choices else 650)
                mousewheel True
                draggable True
                yinitial 1.0
                vbox:
                    spacing 10
                    xfill True
                    for sender, body_txt in messages:
                        frame:
                            xalign (1.0 if sender == "me" else 0.0)
                            xmaximum 390
                            background Frame(
                                "HeartlineOS_Lite_Free/UI/Buttons/btn_strawberry_hover.png" if sender == "me" else "HeartlineOS_Lite_Free/UI/Buttons/btn_skysoda_normal.png",
                                36, 28, 36, 28
                            )
                            padding (22, 14, 22, 14)
                            text body_txt color "#4a334d" size 19
            if reply_choices:
                vbox:
                    spacing 8
                    xfill True
                    for r_label, r_val in reply_choices:
                        textbutton r_label:
                            xfill True
                            activate_sound "HeartlineOS_Lite_Free/Audio/SFX/12_msg_send_swoosh.wav"
                            action Return(r_val)
            else:
                textbutton "Close Phone":
                    xalign 0.5
                    activate_sound "HeartlineOS_Lite_Free/Audio/SFX/04_swipe_cancel.wav"
                    action Return(None)

screen heartline_social_post(author="Ren_Arch", subtitle="2 mins ago • Campus Rooftop", caption="Golden hour sodas before studio critique.", likes=128):
    default liked = False
    modal True
    zorder 88
    add Solid("#1e142499")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 560
        background Frame("HeartlineOS_Lite_Free/UI/Panels/modal_settings_window.png", 48, 96, 48, 48)
        padding (36, 30, 36, 30)
        vbox:
            spacing 14
            xfill True
            text "@[author]" color "#4a334d" size 24 bold True
            text "[subtitle]" color "#8c6d91" size 15
            add "HeartlineOS_Lite_Free/Backgrounds/bg_scene_01_1080p.jpg" size (488, 274)
            text "[caption]" color "#4a334d" size 19
            hbox:
                spacing 16
                textbutton ("♥ Liked ({})".format(likes + 1) if liked else "♡ Like ({})".format(likes)):
                    activate_sound "HeartlineOS_Lite_Free/Audio/SFX/08_sticker_pop.wav"
                    action ToggleScreenVariable("liked")
                textbutton "Done":
                    xalign 1.0
                    action Return(liked)

screen heartline_affection_toast(char_name="REN", delta="+5 ♥"):
    zorder 95
    timer 2.4 action Hide("heartline_affection_toast")
    frame:
        xalign 0.5
        ypos 32
        background Frame("HeartlineOS_Lite_Free/UI/Panels/toast_banner.png", 36, 24, 36, 24)
        padding (32, 14, 32, 14)
        text "[char_name] Affection [delta]" color "#4a334d" size 21 bold True

