# Ren'Py 8 | call screen neon_breach_lite() | _return is the chosen string.
# The matching NeonBreach_Lite_Free/ folder is optional.
screen neon_breach_lite(prompt="Select route", options=("Sky bridge", "Tunnel")):
    modal True
    $ idle = "NeonBreach_Lite_Free/UI/Buttons/btn_normal.png"
    $ over = "NeonBreach_Lite_Free/UI/Buttons/btn_hover.png"
    $ click = "NeonBreach_Lite_Free/Audio/SFX/ui_click_confirm.wav"
    frame:
        align (0.5, 0.5)
        background Solid("#231e29f5")
        padding (30, 25)
        vbox:
            spacing 14
            text prompt size 28 color "#ecffff" xalign 0.5
            for caption in options:
                textbutton caption:
                    xalign 0.5
                    xysize (380, 80)
                    background (Transform(idle, xysize=(380, 80)) if renpy.loadable(idle) else Solid("#0b202e"))
                    hover_background (Transform(over, xysize=(380, 80)) if renpy.loadable(over) else Solid("#12445b"))
                    text_color "#ecffff"
                    text_size 23
                    text_align 0.5
                    text_xalign 0.5
                    text_yalign 0.5
                    activate_sound (click if renpy.loadable(click) else None)
                    action Return(caption)
