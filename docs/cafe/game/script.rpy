# The Last Tram | Standalone Ren'Py project. Change the two replies below.
define config.name = "The Last Tram"
define config.screen_width = 1280
define config.screen_height = 720
define config.save_directory = "HonghongLastTram01"
define config.rollback_enabled = False
define config.has_autosave = False
define config.has_quicksave = False
define config.game_menu_action = None
define config.quit_action = Quit(confirm=False)
define config.check_conflicting_properties = True

default drink = ""
default coins = 0
default quiet = False
default level = 1.0

init python:
    def tram_mix():
        renpy.music.set_volume(0.0 if quiet else level, delay=0.18, channel="music")
        renpy.music.set_volume(0.0 if quiet else 1.0, delay=0.0, channel="sound")
define replies = {
    "Matcha": "Foam on my nose? My sister used to call that a snow moustache.",
    "Peach tea": "She packed peaches for every trip. I think I’ll take the long way home."
}

screen tram_button(caption, do):
    fixed:
        xysize (310,78)
        add Solid("#fff8ef") pos (19,17) xysize (272,43)
        textbutton caption:
            xysize (310, 78)
            background Transform("media/button.png", xysize=(310, 78))
            hover_background Transform("media/focus.png", xysize=(310, 78))
            text_color "#452822"
            text_size 24
            text_bold True
            text_xalign 0.5
            text_yalign 0.56
            padding (0, 0)
            action do

screen counter(speaker, line, choices):
    add "media/room.jpg" xysize (1280,720)
    add Solid("#27161b22")
    frame:
        pos (50, 42)
        background Solid("#291918ec")
        padding (20, 12)
        hbox:
            spacing 12
            add "media/cup.png" xysize (36,36)
            text "THE LAST TRAM   /   11:48 PM" color "#ffe1b2" size 21 yalign 0.5
    frame:
        align (1.0, 0.0)
        offset (-50,42)
        padding (20,12)
        background Solid("#291918ec")
        hbox:
            spacing 12
            add "media/coin.png" xysize (36,36)
            text "[coins]" color "#ffe1b2" size 24 yalign 0.5
            textbutton ("Sound off" if quiet else "Sound on"):
                action [ToggleVariable("quiet"), Function(tram_mix)]
                text_color "#fff7ee"
                text_hover_color "#b6edcc"
                text_size 20
                yalign 0.5
    frame:
        align (0.5,1.0)
        yoffset -42
        xsize 1050
        background Solid("#2b1a18f2")
        padding (38,26)
        vbox:
            spacing 12
            text speaker size 21 color "#ffce89" bold True
            text line size 30 color "#fff9ee" xmaximum 970 yminimum 78
            hbox:
                spacing 18
                for choice in choices:
                    use tram_button(choice, Return(choice))

label start:
    $ coins = 0
    $ drink = ""
    call screen counter("CLOSING TIME", "You’re stacking the chairs when someone taps on the glass.", ["Open the door", "Quit"])
    if _return == "Quit":
        $ renpy.quit()
    play music "media/rain.ogg" loop fadein 0.25
    play sound "media/bell.wav"
    call screen counter("A GUEST ARRIVES", "A woman steps inside, shaking rain off two tram tickets.", ["Greet her"])
    $ level = 0.32
    $ tram_mix()
    call screen counter("MINA", "My sister’s on the last tram. Could you make me something that tastes like home?", ["Matcha", "Peach tea"])
    $ drink = _return
    play sound "media/tap.wav"
    $ answer = replies[drink]
    call screen counter("MINA   /   " + drink.upper(), answer, ["Take payment"])
    $ coins += 1
    play sound "media/tip.wav"
    $ level = 1.0
    $ tram_mix()
    call screen counter("PAID   /   +1 COIN", "Two sisters wave from the tram. The last cup is still warm.", ["Play again", "Quit"])
    stop music fadeout 0.25
    if _return == "Play again":
        jump start
    $ renpy.quit()
