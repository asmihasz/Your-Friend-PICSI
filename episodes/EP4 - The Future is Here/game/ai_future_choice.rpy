#will you accept or reject future script
define config.gl2 = True

#stop music fadeout 3.0

## ----------------------------- FONT ----------------------------------------
define GLITCH_FONT = "fonts/GlitchGoblin.otf"

init -1 python:
    #font list
    gui.text_font = "fonts/GlitchGoblin.otf"
    gui.name_text_font = "fonts/GlitchGoblin.otf"
    gui.interface_text_font = "fonts/GlitchGoblin.otf"
    gui.button_text_font = "fonts/GlitchGoblin.otf"
    gui.choice_button_text_font = "fonts/GlitchGoblin.otf"

##--Layout--
define CHOICE_GLITCH_SECONDS = 5.0       # length of the transition before jumping

define TITLE_W = 1500
define TITLE_H = 170
define TITLE_Y = 50
define TITLE_SIZE = 66

define BTN_W = 640
define BTN_H = 360
define BTN_TEXT_SIZE = 36
define BTN_YALIGN = 0.55      # 0.0 = top, 1.0 = bottom (was 0.55)
define BTN_YOFFSET = 0        # extra pixels: positive = lower, negative = higher

define GLOW_SPREAD = 60                  # extra room around glows so the blur isn't clipped was 80
define GLOW_BLUR = 32
##--colors--
define COL_RED_GLOW   = "#ff1a2e"
define COL_BLUE_GLOW  = "#2046ff"        # dark-ish blue for the title glow
define COL_BLUE_BTN   = "#3a7bff"
define COL_RED_BTN    = "#ff2a3a"
define COL_BLUE_FILL  = "#14309e"
define COL_RED_FILL   = "#8f0f1a"
#--glitch stuff--
define GLITCH_PROFILES = {

    # --- mellow hover glitches ---
    "hover_accept": dict(
        palette=[("#5aa0ff", 5), ("#ffffff", 3), ("#a8d0ff", 3)],
        start=0.0, end=1.0, duration=0.6,
        bars_lo=0, bars_hi=7, bar_h=14, width_max=0.25, blocks_hi=0,
        alpha_lo=0.05, alpha_hi=0.16, flash_max=0.0, fps=14),

    "hover_reject": dict(
        palette=[("#ff4a55", 5), ("#ffffff", 3), ("#ffb0b5", 3)],
        start=0.0, end=1.0, duration=0.6,
        bars_lo=0, bars_hi=7, bar_h=14, width_max=0.25, blocks_hi=0,
        alpha_lo=0.05, alpha_hi=0.16, flash_max=0.0, fps=14),

    # --- 5 second click transitions: main color + white + a TINY bit of the other ---
    "go_accept": dict(
        palette=[("#2f6dff", 6.0), ("#ffffff", 3.0), ("#ff2a3a", 0.5)],
        start=0.0, end=1.0, duration=CHOICE_GLITCH_SECONDS,
        bars_lo=2, bars_hi=150, bar_h=70, width_max=1.0, blocks_hi=45,
        alpha_lo=0.15, alpha_hi=0.85, flash_max=0.5, fps=30),

    "go_reject": dict(
        palette=[("#ff1f2f", 6.0), ("#ffffff", 3.0), ("#2f6dff", 0.5)],
        start=0.0, end=1.0, duration=CHOICE_GLITCH_SECONDS,
        bars_lo=2, bars_hi=150, bar_h=70, width_max=1.0, blocks_hi=45,
        alpha_lo=0.15, alpha_hi=0.85, flash_max=0.5, fps=30),
}

## Glitch Engine
init python:

    class GlitchOverlay(renpy.Displayable):
        """Draws randomly placed colored slices/blocks/flashes over the screen."""

        def __init__(self, profile, **kwargs):
            super(GlitchOverlay, self).__init__(**kwargs)
            self.p = profile
            self.total_weight = sum(w for c, w in profile["palette"])

        def level(self, st):
            p = self.p
            if p["duration"] <= 0:
                return p["end"]
            t = min(st / float(p["duration"]), 1.0)
            return p["start"] + (p["end"] - p["start"]) * t

        def pick(self):
            r = renpy.random.random() * self.total_weight
            for color, weight in self.p["palette"]:
                r -= weight
                if r <= 0:
                    return color
            return self.p["palette"][-1][0]

        def tinted(self, alpha):
            return Solid(Color(self.pick()).replace_opacity(max(0.0, min(1.0, alpha))))

        def render(self, w, h, st, at):
            p = self.p
            k = self.level(st)
            rv = renpy.Render(w, h)

            w = int(w)
            h = int(h)

            # Full-screen tint flicker
            if renpy.random.random() < p["flash_max"] * k:
                a = (0.04 + 0.20 * k) * renpy.random.random()
                rv.blit(renpy.render(self.tinted(a), w, h, st, at), (0, 0))

            # Horizontal slice bars
            n = int(p["bars_lo"] + (p["bars_hi"] - p["bars_lo"]) * k)
            a_max = p["alpha_lo"] + (p["alpha_hi"] - p["alpha_lo"]) * k
            min_w = int(w * 0.03)
            for i in range(n):
                max_w = max(min_w + 1, int(w * (0.10 + (p["width_max"] - 0.10) * k)))
                bw = renpy.random.randint(min_w, max_w)
                bh = renpy.random.randint(2, max(3, int(4 + p["bar_h"] * k)))
                x = renpy.random.randint(-bw // 4, w - (bw * 3) // 4)
                y = renpy.random.randint(0, max(1, h - bh))
                a = a_max * (0.3 + 0.7 * renpy.random.random())
                rv.blit(renpy.render(self.tinted(a), bw, bh, st, at), (x, y))

            # Square corruption blocks
            nb = int(p["blocks_hi"] * k * k)
            for i in range(nb):
                s = renpy.random.randint(30, int(60 + 300 * k))
                bw = s
                bh = max(8, int(s * (0.2 + 0.8 * renpy.random.random())))
                x = renpy.random.randint(0, max(1, w - bw))
                y = renpy.random.randint(0, max(1, h - bh))
                a = a_max * 0.5 * renpy.random.random()
                rv.blit(renpy.render(self.tinted(a), bw, bh, st, at), (x, y))

            renpy.redraw(self, 1.0 / p["fps"])
            return rv

    def make_glitch(name):
        return GlitchOverlay(GLITCH_PROFILES[name])

    def glow_layer(w, h, color, spread=None, blur=None):
        """A blurred solid rectangle with transparent padding so the glow can bleed outward."""
        spread = GLOW_SPREAD if spread is None else spread
        blur = GLOW_BLUR if blur is None else blur
        return Transform(
            Fixed(Solid(color, xsize=w, ysize=h, xalign=0.5, yalign=0.5),
                    xsize=w + spread * 2, ysize=h + spread * 2),
            blur=blur)

    def jitter_fn(trans, st, at):
        """Whole-background shake/zoom that grows over CHOICE_GLITCH_SECONDS."""
        k = min(st / float(CHOICE_GLITCH_SECONDS), 1.0) ** 2
        amp = int(3 + 45 * k)
        trans.xoffset = renpy.random.randint(-amp, amp)
        trans.yoffset = renpy.random.randint(-amp, amp)
        if renpy.random.random() < 0.15 * k:
            trans.xoffset *= 3
        trans.zoom = 1.0 + 0.05 * k * renpy.random.random()
        return 0.03

##glitch transforms (needs tweaking)
transform glow_pulse:
    alpha 0.70
    ease 1.3 alpha 1.0
    ease 1.3 alpha 0.70
    repeat

transform glow_hot:
    alpha 1.0
    ease 0.15 alpha 0.80
    ease 0.15 alpha 1.0
    repeat

transform glitch_jitter:
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    function jitter_fn

transform option_fade(a=1.0):
    alpha a

## styles
style ai_title_text:
    font GLITCH_FONT
    size TITLE_SIZE
    color "#ffffff"
    text_align 0.5
    outlines [(2, "#000000", 0, 0)]

style ai_option_text:
    font GLITCH_FONT
    size BTN_TEXT_SIZE
    color "#ffffff"
    text_align 0.5
    outlines [(3, "#000000", 0, 0)]

## the actual displayed logic
screen ai_future_choice(accept_text, reject_text):

    modal True
    zorder 100

    default hover = None
    default chosen = None
    $ options = [
        ("reject", reject_text, 0.04, COL_RED_BTN, COL_RED_FILL),     # left
        ("accept", accept_text, 0.96, COL_BLUE_BTN, COL_BLUE_FILL),   # right
    ]

    ## Title glow
    fixed:
        xysize (TITLE_W, TITLE_H)
        xalign 0.5
        ypos TITLE_Y

        add glow_layer(TITLE_W // 2, TITLE_H, COL_RED_GLOW) pos (-GLOW_SPREAD, -GLOW_SPREAD) at glow_pulse
        add glow_layer(TITLE_W // 2, TITLE_H, COL_BLUE_GLOW) pos (TITLE_W // 2 - GLOW_SPREAD, -GLOW_SPREAD) at glow_pulse

        add Solid(COL_RED_GLOW) pos (-4, -4) xysize (TITLE_W // 2 + 4, TITLE_H + 8)
        add Solid(COL_BLUE_GLOW) pos (TITLE_W // 2, -4) xysize (TITLE_W // 2 + 4, TITLE_H + 8)

        add Solid("#000000") xysize (TITLE_W, TITLE_H)
        text "Will you Accept or Reject this Future?" style "ai_title_text" align (0.5, 0.5) xsize (TITLE_W - 80)

    ## The 2 buttons
    for key, txt, xa, glow, fill in options:

        $ hot = (hover == key) or (chosen == key)

        button:
            xysize (BTN_W, BTN_H)
            align (xa, BTN_YALIGN)
            yoffset BTN_YOFFSET
            background None
            sensitive (not chosen)
            hovered SetScreenVariable("hover", key)
            unhovered SetScreenVariable("hover", None)
            action [SetScreenVariable("chosen", key),
                    Function(renpy.show_layer_at, glitch_jitter, layer="master")]

            fixed at option_fade(0.3 if (chosen and chosen != key) else 1.0):
                add glow_layer(BTN_W, BTN_H, glow) pos (-GLOW_SPREAD, -GLOW_SPREAD) at (glow_hot if hot else glow_pulse)
                add Solid("#000000") xysize (BTN_W, BTN_H)
                add Solid(fill) pos (6, 6) xysize (BTN_W - 12, BTN_H - 12)
                text txt style "ai_option_text" align (0.5, 0.5) xsize (BTN_W - 80)

    ## hover glitch effect
    if hover and not chosen:
        #play sound "audio/glitch.mp3"
        add make_glitch("hover_" + hover)

    ## the crazy glitch effect after clicking
    if chosen:
        #play sound "audio/glitch2.mp3"
        add make_glitch("go_" + chosen)
        timer CHOICE_GLITCH_SECONDS action Return(chosen)

## Jumping to endings
label ai_future_choice(accept_text, reject_text, accept_label=None, reject_label=None):

    call screen ai_future_choice(accept_text, reject_text)

    $ ai_choice = _return

    # stop the background shake and cut away
    $ renpy.show_layer_at([], layer="master")
    scene black

    if ai_choice == "accept":
        if accept_label:
            jump expression accept_label
    else:
        if reject_label:
            jump expression reject_label

    return ai_choice