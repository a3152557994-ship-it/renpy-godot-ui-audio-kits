# Ren'Py 8 | call screen cozy_frost_lite() | _return is the chosen string.
# The matching CozyFrost_Lite_Free/ folder is optional.
screen cozy_frost_lite(prompt="What will you serve?", options=("Matcha", "Peach tea")):
    modal True
    $ idle = "CozyFrost_Lite_Free/UI/Buttons/btn_cream_normal.png"
    $ over = "CozyFrost_Lite_Free/UI/Buttons/btn_cream_hover.png"
    $ click = "CozyFrost_Lite_Free/Audio/SFX/03_ui_confirm_chime.wav"
    frame:
        align (0.5, 0.5)
        background Solid("#fff8effa")
        padding (30, 25)
        vbox:
            spacing 14
            text prompt size 28 color "#452625" xalign 0.5
            for caption in options:
                textbutton caption:
                    xalign 0.5
                    xysize (380, 80)
                    background (Transform(idle, xysize=(380, 80)) if renpy.loadable(idle) else Solid("#ffeaca"))
                    hover_background (Transform(over, xysize=(380, 80)) if renpy.loadable(over) else Solid("#ffdcad"))
                    text_color "#452625"
                    text_size 23
                    text_align 0.5
                    text_xalign 0.5
                    text_yalign 0.5
                    activate_sound (click if renpy.loadable(click) else None)
                    action Return(caption)
