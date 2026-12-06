# ==============================================================================
# PIXEL HARVEST v1.0 — 100% Zero-AI Ren'Py 8 Pixel Cozy RPG / Farming GUI & Audio
# Drop `PixelHarvest_Pro/` + this `.rpy` file into your Ren'Py `game/` directory!
# ==============================================================================

init -2 python:
    renpy.music.register_channel("ph_duck", mixer="music", loop=True, tight=True)

    def pixel_harvest_play_bgm(stem_name="01_Morning_Meadow", fadein=0.4):
        main_ogg = "PixelHarvest_Pro/Audio/BGM/{}_Loop.ogg".format(stem_name)
        duck_ogg = "PixelHarvest_Pro/Audio/BGM_Dialogue_Layers/{}_Dialogue_Soft_Loop.ogg".format(stem_name)
        if renpy.loadable(main_ogg):
            renpy.music.play(main_ogg, channel="music", loop=True, fadein=fadein, synchro_start=True)
            renpy.music.set_volume(1.0, delay=0.0, channel="music")
        if renpy.loadable(duck_ogg):
            renpy.music.play(duck_ogg, channel="ph_duck", loop=True, fadein=fadein, synchro_start=True)
            renpy.music.set_volume(0.0, delay=0.0, channel="ph_duck")

    def pixel_harvest_set_ducking(enable=True, delay=0.22):
        if renpy.music.get_playing(channel="ph_duck"):
            renpy.music.set_volume(0.0 if enable else 1.0, delay=delay, channel="music")
            renpy.music.set_volume(1.0 if enable else 0.0, delay=delay, channel="ph_duck")
        else:
            renpy.music.set_volume(0.45 if enable else 1.0, delay=delay, channel="music")

init offset = 2

define config.main_menu_music = "PixelHarvest_Pro/Audio/BGM/01_Morning_Meadow_Loop.ogg"

style window:
    background Frame("PixelHarvest_Pro/UI/Panels/vn_dialogue_box_pixel.png", 24, 24, 24, 24)
    padding (48, 36, 48, 36)
    ysize 248

style say_window is window:
    background Frame("PixelHarvest_Pro/UI/Panels/vn_dialogue_box_pixel.png", 24, 24, 24, 24)
    padding (48, 36, 48, 36)
    ysize 248

style say_dialogue:
    color "#402416"

style say_label:
    color "#203622"

style namebox:
    background Frame("PixelHarvest_Pro/UI/Panels/vn_nameplate_pixel.png", 24, 16, 24, 16)
    padding (24, 8, 24, 8)

style choice_button:
    idle_background Frame("PixelHarvest_Pro/UI/Panels/vn_choice_normal.png", 24, 20, 24, 20)
    hover_background Frame("PixelHarvest_Pro/UI/Panels/vn_choice_hover.png", 24, 20, 24, 20)
    padding (32, 16, 32, 16)
    xsize 760
    hover_sound "PixelHarvest_Pro/Audio/SFX/02_pixel_hover_tick.wav"
    activate_sound "PixelHarvest_Pro/Audio/SFX/01_wood_tap_confirm.wav"

style choice_button_text:
    idle_color "#402416"
    hover_color "#203622"

style button:
    idle_background Frame("PixelHarvest_Pro/UI/Buttons/btn_oak_normal.png", 24, 20, 24, 20)
    hover_background Frame("PixelHarvest_Pro/UI/Buttons/btn_oak_hover.png", 24, 20, 24, 20)
    selected_background Frame("PixelHarvest_Pro/UI/Buttons/btn_oak_pressed.png", 24, 20, 24, 20)
    insensitive_background Frame("PixelHarvest_Pro/UI/Buttons/btn_oak_disabled.png", 24, 20, 24, 20)
    padding (28, 14, 28, 14)
    hover_sound "PixelHarvest_Pro/Audio/SFX/02_pixel_hover_tick.wav"
    activate_sound "PixelHarvest_Pro/Audio/SFX/01_wood_tap_confirm.wav"

style button_text:
    idle_color "#402416"
    hover_color "#203622"
    insensitive_color "#8c847c"

screen pixel_harvest_hud(season_day="SPRING • DAY 14", gold=1250):
    zorder 50
    frame:
        xpos 24
        ypos 20
        xsize 440
        ysize 88
        background Frame("PixelHarvest_Pro/UI/Panels/hud_farm_bar_pixel.png", 24, 20, 24, 20)
        padding (24, 14, 24, 14)
        hbox:
            xfill True
            yalign 0.5
            text "[season_day]" color "#402416" size 21 bold True
            text "[gold] G" color "#b35818" size 22 bold True xalign 1.0
