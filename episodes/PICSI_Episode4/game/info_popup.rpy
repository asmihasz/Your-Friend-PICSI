
## --popups-- [hopefully can impliment repeatedly throughout the episode for learning; ATM its just at the ending]

define POPUP_FONT = "fonts/GlitchGoblin.otf"

##layout and colors
define POP_W = 1150                 # popup size (1920x1080 game): big chunk, not the whole screen
define POP_H = 660 #was 640
define POP_FILL = "#10309a"         # blue body
define POP_EDGE = "#8cc0ff"         # crisp light-blue outline
define POP_GLOW = "#3a7bff"         # glow color
define POP_SPREAD = 60              # transparent padding so the blur isn't clipped
define POP_BLUR = 32 #was 32
define POP_DIM = "#000000a0"        # screen dimming behind the popup

define POP_BTN_W = 380
define POP_BTN_H = 100
define POP_WARP_TIME = 0.75          # seconds for the warp-in (text starts after this)

##helper logic for glow
init python:
    def popup_glow(w, h, color, spread=None, blur=None):
        #blur and bleed outwards
        spread = POP_SPREAD if spread is None else spread
        blur = POP_BLUR if blur is None else blur
        return Transform(
            Fixed(Solid(color, xsize=w, ysize=h, xalign=0.5, yalign=0.5),
                xsize=w + spread * 2, ysize=h + spread * 2),
            blur=blur)

##transforms
define POP_TITLE_Y = 50         # title height on normal popups (px from top of popup)
define POP_BIG_TITLE_Y = 110    # title height on the big, description-less version (was ~190)
define POP_BTN_MARGIN = 50      # gap between the button and the popup's bottom edge (was 50 then 25)

transform popup_warp:
    align (0.5, 0.5)
    zoom 0.0 alpha 0.0
    easeout_back POP_WARP_TIME zoom 1.0 alpha 1.0

transform popup_pulse:
    alpha 0.70
    ease 1.3 alpha 1.0
    ease 1.3 alpha 0.70
    repeat

transform popup_pulse_hot:
    alpha 1.0
    ease 0.15 alpha 0.8
    ease 0.15 alpha 1.0
    repeat

##--styles--
style popup_title_text:
    font POPUP_FONT
    size 96
    color "#ffffff"
    text_align 0.5

style popup_title_big_text:
    font POPUP_FONT
    size 150
    color "#ffffff"
    text_align 0.5

style popup_desc_text:
    font POPUP_FONT
    size 46
    color "#ffffff"
    text_align 0.5
    slow_cps True               # use the player's Text Speed preference (typewriter)
    textshader "zoom"           # each letter pops/zooms into place as it's typed

style popup_button_text:
    font POPUP_FONT
    size 48
    color "#000000"
    text_align 0.5

##--screen--
screen info_popup(title, desc=None, button_text="Continue"):

    modal True
    zorder 200

    default ready = False       # becomes True once the warp-in has finished
    default bhover = False
    $ big = (desc is None)

    add Solid(POP_DIM)

    timer POP_WARP_TIME action SetScreenVariable("ready", True)

    fixed at popup_warp:
        xysize (POP_W, POP_H)

        # glow + crisp outline + blue body
        add popup_glow(POP_W, POP_H, POP_GLOW) pos (-POP_SPREAD, -POP_SPREAD) at popup_pulse
        add Solid(POP_EDGE) pos (-4, -4) xysize (POP_W + 8, POP_H + 8)
        add Solid(POP_FILL) xysize (POP_W, POP_H)

        # title: top-center normally, bigger and centered when there is no description
        text title:
            style ("popup_title_big_text" if big else "popup_title_text")
            xalign 0.5
            ypos (POP_BIG_TITLE_Y if big else POP_TITLE_Y)
            xsize (POP_W - 100)

        # description (typewriter starts after the warp-in finishes)
        if desc and ready:
            text desc:
                style "popup_desc_text"
                xalign 0.5
                ypos 200 #was 230
                xsize (POP_W - 160)

        # continue button: white fill, white glow, black text, bottom-center
        button:
            xysize (POP_BTN_W, POP_BTN_H)
            xalign 0.5
            ypos (POP_H - POP_BTN_H - POP_BTN_MARGIN)
            background None
            hovered SetScreenVariable("bhover", True)
            unhovered SetScreenVariable("bhover", False)
            action Return()

            fixed:
                add popup_glow(POP_BTN_W, POP_BTN_H, "#ffffff", spread=60, blur=22) pos (-60, -60) at (popup_pulse_hot if bhover else popup_pulse)
                add Solid("#ffffff") xysize (POP_BTN_W, POP_BTN_H)
                text button_text style "popup_button_text" align (0.5, 0.5)

default ending_name = ""
label futurist_popups: # just call this

    call screen info_popup(
        "Futurist",
        "Someone who explores possible, probable, and preferable futures in order to help people, organizations, and governments make real-world changes.",
        "Continue")

    call screen info_popup(ending_name, None, "Finish")

    return