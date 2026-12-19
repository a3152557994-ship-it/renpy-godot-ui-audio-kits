# Ren'Py 8 | call screen heartline_os_lite() | _return is the chosen string.
# The matching HeartlineOS_Lite_Free/ folder is optional.
screen heartline_os_lite(prompt="Meet at the station?", options=("On my way", "Wait for me")):
    modal True
    $ idle = "HeartlineOS_Lite_Free/UI/Buttons/btn_strawberry_normal.png"
    $ over = "HeartlineOS_Lite_Free/UI/Buttons/btn_strawberry_hover.png"
    $ click = "HeartlineOS_Lite_Free/Audio/SFX/03_heart_confirm.wav"
    frame:
        align (0.5, 0.5)
        background Solid("#fff8effa")
        padding (30, 25)
        vbox:
            spacing 14
            text prompt size 28 color "#481832" xalign 0.5
            for caption in options:
                textbutton caption:
                    xalign 0.5
                    xysize (380, 80)
                    background (Transform(idle, xysize=(380, 80)) if renpy.loadable(idle) else Solid("#ffe5ef"))
                    hover_background (Transform(over, xysize=(380, 80)) if renpy.loadable(over) else Solid("#ffcad9"))
                    text_color "#481832"
                    text_size 23
                    text_align 0.5
                    text_xalign 0.5
                    text_yalign 0.5
                    activate_sound (click if renpy.loadable(click) else None)
                    action Return(caption)
