#--defs for head
define head_pt = (0.49, 0.25) #(.49, .33)

define HEAD_H = 170.0 # 260 = defult then readujsted to a defult of 190
define ZF = 1080.0 / HEAD_H #doesnt work with a wacky monitor cause it wont be 1920/1080

#Lock Screen mechanic for transitions and stuff
init python:
    def lock_screen():
        renpy.config.allow_skipping = False
        store._dismiss_pause = False
        #store.quick_menu = False

    def unlock_screen():
        renpy.config.allow_skipping = True
        store._dismiss_pause = True
        #store.quick_menu = True

window hide
$ lock_screen ()    #change but for faster debugging for now

# Camera zooms toward the head
transform zoom_to_head:
    transform_anchor True
    anchor head_pt
    pos head_pt
    ease 4.5 zoom ZF

# Fades onto brain
transform head_scan_in:
    anchor (0.5, 0.5)
    pos head_pt
    zoom HEAD_H / 1080.0
    alpha 0.0
    pause 0.5
    linear 3.2 alpha 1.0

# once head fills the screen it goes full brain mode
transform full_scan_in:
    alpha 0.0
    pause 3.7
    linear 0.8 alpha 1.0

# Puts the camera back to normal
transform cam_reset:
    transform_anchor False
    anchor (0.0, 0.0)
    pos (0.0, 0.0)
    zoom 1.0
    alpha 1.0

label brain_transition:
    window hide
    #$ lock_screen()     #change but fast debugging for now

    show brain_head at head_scan_in                       # on the head in the scene
    show bg fmriscan onlayer overlay at full_scan_in       # fills screen at the end
    show layer master at zoom_to_head
    pause 4.5

    #scene change
    scene bg fmriscan
    show layer master at cam_reset
    hide bg fmriscan onlayer overlay
    #show screen brain_labels          #labels appear over

    $ unlock_screen()  

    call screen brain_labels #call waits till choice vrs show doesnt

#labels

#--BRAIN LABELS--

define BRAIN_FONT = "fonts/GlitchGoblin.otf"
define LABEL_COLOR = "#ffffff"
define LABEL_HOVER = "#ffe27a"
define REGION_STRENGTH = 0.75 #strength of the fill (.6)
#--new def stuff for blob
##--blob parameters
##baked in with seed
define BLOB_SEED = 8             #reroll this to gamble the shape
define BLOB_LUMPS = 5            # how many bumps/harmonics make up the outline (2 = simple, 7 = very lumpy)
define BLOB_WOBBLE = 0.45        # how far the outline strays from an oval (0 = perfect oval, 0.45 = amoeba)
define BLOB_ROUGHNESS = 0.85      # higher = smooth big bulges, lower = more small ripples
define BLOB_SIZE_BOOST = 1.35    # final blob size relative to your region ovals (1.0 = same size)
define BLOB_EDGE_SOLID = 0.80    # where the solid fill ends (fraction of the blob radius)
define BLOB_EDGE_FADE = 1.30     # where the soft edge fades to nothing (bigger = softer, wider glow)
define BLOB_RES = 0.5            # image resolution (0.5 = half-size images, scaled back up; faster startup)
define BLOB_UP = 1.0 / BLOB_RES  # leave this alone
define BLOB_REGION_SCALE = {     # per-region size multipliers
    "secured": 1.0, "indifferent": 1.0, "excited": 1.0, "scared": 1.0,
}

##spread animation
define SPREAD_START = 0.04       # starting size when you hover (fraction of the final size)
define SPREAD_TIME = 0.85        # seconds to flow outward
define SPREAD_OVERSHOOT = 1.12   # swells past the final size, then settles back (1.0 = no overshoot)
define SPREAD_SETTLE = 0.45      # seconds to settle back down
define SPREAD_FADE = 0.20        # seconds to fade in at the start

##layers for the blob with amazing effects
##  scale    : size relative to the others      delay    : seconds before this layer starts spreading
##  alpha    : opacity of this layer            color    : (R, G, B)
##  sway     : degrees it rocks back and forth  sway_t   : seconds per rock
##  breathe  : size pulse (0.05 = 5%)           breathe_t: seconds per pulse
##  squash   : goopy stretch (0.05 = 5%)        squash_t : seconds per stretch
define BLOB_LAYERS = [
    dict(scale=1.00, delay=0.00, alpha=0.65, color=(255, 226, 80),
        sway=6,  sway_t=2.6, breathe=0.04, breathe_t=1.7, squash=0.05, squash_t=2.0),
    dict(scale=0.88, delay=0.10, alpha=0.55, color=(255, 200, 60),
        sway=-9, sway_t=3.1, breathe=0.06, breathe_t=2.3, squash=0.07, squash_t=2.7),
    dict(scale=1.08, delay=0.20, alpha=0.40, color=(255, 240, 140),
        sway=5,  sway_t=3.7, breathe=0.05, breathe_t=2.9, squash=0.06, squash_t=3.3),
]
#-end of new def stuff for blob-
#--blob grow transition--
##brain fill transition
define GROW_TIME = 2.5              # total seconds from click to jump
define GROW_POWER = 3             # acceleration: 1 = constant speed, 2 = gentle, 3 = strong, 5 = explosive at the end
define GROW_OVERFILL = 1.25         # how big the blobs aim to get, relative to "just covers the brain" (raise if gaps show)
define GROW_WOBBLE = 2.0            # keeps the liquid sway/squash going while growing (0 = freeze it, 2 = extra gooey)
define GROW_LAYER_ALPHA_END = .75   # blob layers fade toward this opacity as they grow (1.0 = solid)

##total solid for when transition knows to stop
define GROW_FILL_COLOR = "#ffe250"  # match your blob color
define GROW_FILL_START = 0.55       # fraction of GROW_TIME when the solid fill starts fading in (0.0 = from the start, 0.9 = only at the very end)
define GROW_FILL_ALPHA = .75        # opacity the fill ends at

## brain silhouette (what the blobs are clipped to)
define BRAIN_MASK_MODE = "image"    # "image" = use your brain_head cut-out, "oval" = use the ellipse below instead
define BRAIN_MASK_IMAGE = "brain_head"
define BRAIN_OVAL = (962, 540, 628, 535)   # ellipse of the brain: center x, center y, radius x, radius y (screen pixels)
define BRAIN_OVAL_SOFT = 0.03       # edge softness of the oval mask (only used in "oval" mode)

default grow_t0 = 0.0               # internal clock, leave alone
#-end of blob grow-
define BRAIN_LABELS = [
    ("Secured",     (540, 455, 100, 42, 0), (360, 190),   60, "secured"),      # ventromedial prefrontal cortex
    ("Indifferent", (640, 568, 78, 42, 0), (360, 840),   60, "indifferent"),  # anterior cingulate cortex
    ("Excited",     (790, 450, 105, 58, 10), (1620, 120), 1900, "excited"),     # nucleus accumbens / caudate head
    ("Scared",      (880, 720, 100, 55, -10), (1700, 780), 1900, "scared"),      # amygdala (medial temporal)
]
init python:
    class Leader(renpy.Displayable):
        #line draw
        def __init__(self, pts, color, width=4, **kw):
            super(Leader, self).__init__(**kw)
            self.pts = pts
            self.color = color
            self.width = width

        def render(self, w, h, st, at):
            r = renpy.Render(w, h)
            c = r.canvas()
            for a, b in zip(self.pts, self.pts[1:]):
                c.line(self.color, a, b, self.width)
            return r

# Soft yellow fill in the shape of a tilted oval:
    # solid inside the region, then a soft fade just past its edge.
init 1 python:
    import math, random, zlib, struct

    def _blob_png(rx, ry, angle, color, seed, name):
        rng = random.Random(seed)
        ks = list(range(2, 2 + BLOB_LUMPS))
        weights = [1.0 / ((k - 1) ** BLOB_ROUGHNESS) for k in ks]
        total = sum(weights)
        harm = [(k, BLOB_WOBBLE * w / total, rng.uniform(0.0, 2.0 * math.pi))
                for k, w in zip(ks, weights)]

        reach = BLOB_EDGE_FADE * (1.0 + BLOB_WOBBLE)
        rx = rx * BLOB_SIZE_BOOST * BLOB_RES
        ry = ry * BLOB_SIZE_BOOST * BLOB_RES
        half = int(math.ceil(max(rx, ry) * reach)) + 2
        size = half * 2
        ca = math.cos(math.radians(angle))
        sa = math.sin(math.radians(angle))
        r8, g8, b8 = color

        rows = []
        for y in range(size):
            row = bytearray(b"\x00")
            for x in range(size):
                dx = x - half + 0.5
                dy = y - half + 0.5
                u = dx * ca + dy * sa
                v = -dx * sa + dy * ca
                nu = u / rx
                nv = v / ry
                qn = math.sqrt(nu * nu + nv * nv)
                if qn >= reach:
                    row += bytes((r8, g8, b8, 0))
                    continue
                if qn > 1e-6:
                    th = math.atan2(nv, nu)
                    f = 1.0
                    for k, a, p in harm:
                        f += a * math.sin(k * th + p)
                    q = qn / max(f, 0.25)
                else:
                    q = 0.0
                if q <= BLOB_EDGE_SOLID:
                    al = 1.0
                elif q >= BLOB_EDGE_FADE:
                    al = 0.0
                else:
                    t = (q - BLOB_EDGE_SOLID) / (BLOB_EDGE_FADE - BLOB_EDGE_SOLID)
                    al = 1.0 - t * t * (3 - 2 * t)
                row += bytes((r8, g8, b8, int(255 * REGION_STRENGTH * al)))
            rows.append(bytes(row))
        raw = b"".join(rows)

        def chunk(t, d):
            return (struct.pack(">I", len(d)) + t + d +
                    struct.pack(">I", zlib.crc32(t + d) & 0xffffffff))
        data = (b"\x89PNG\r\n\x1a\n"
                + chunk(b"IHDR", struct.pack(">IIBBBBB", size, size, 8, 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 6))
                + chunk(b"IEND", b""))
        return im.Data(data, name)

    # one blob image per layer, per choice, made once at startup
    REGION_IMAGES = {}
    for _ri, (_t, _r, _e, _x, _target) in enumerate(BRAIN_LABELS):
        REGION_IMAGES[_target] = [
            _blob_png(_r[2], _r[3], _r[4], _L["color"],
                    BLOB_SEED + _ri * 101 + _li * 17,
                    "blob_%s_%d.png" % (_target, _li))
            for _li, _L in enumerate(BLOB_LAYERS)
        ]

init 2 python:
    import math, time, zlib, struct

    ## ---- fallback oval mask (only built when BRAIN_MASK_MODE == "oval") ----
    def _oval_mask_png():
        s = 0.25
        W = int(config.screen_width * s)
        H = int(config.screen_height * s)
        cx, cy, rx, ry = [v * s for v in BRAIN_OVAL]
        rows = []
        for y in range(H):
            row = bytearray(b"\x00")
            for x in range(W):
                q = math.sqrt(((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2)
                if q <= 1.0 - BRAIN_OVAL_SOFT:
                    a = 255
                elif q >= 1.0 + BRAIN_OVAL_SOFT:
                    a = 0
                else:
                    a = int(255 * (1.0 - (q - (1.0 - BRAIN_OVAL_SOFT)) / (2.0 * BRAIN_OVAL_SOFT)))
                row += bytes((255, 255, 255, a))
            rows.append(bytes(row))
        raw = b"".join(rows)
        def chunk(t, d):
            return (struct.pack(">I", len(d)) + t + d +
                    struct.pack(">I", zlib.crc32(t + d) & 0xffffffff))
        data = (b"\x89PNG\r\n\x1a\n"
                + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 6))
                + chunk(b"IEND", b""))
        return im.Data(data, "brain_oval_mask.png")

    BRAIN_OVAL_IMG = _oval_mask_png() if BRAIN_MASK_MODE == "oval" else None

    def brain_mask():
        """White silhouette of the brain (same size as the screen)."""
        if BRAIN_MASK_MODE == "oval":
            return Transform(BRAIN_OVAL_IMG, size=(config.screen_width, config.screen_height))
        # turn every pixel of the cut-out white but keep its transparency
        return Transform(BRAIN_MASK_IMAGE, matrixcolor=ColorizeMatrix("#ffffff", "#ffffff"))

    ## ---- timing ----
    def begin_fill():
        store.grow_t0 = time.time()

    def _grow_t():
        return max(0.0, min((time.time() - store.grow_t0) / GROW_TIME, 1.0))

    ## ---- how far a blob must grow to cover the whole brain from its center ----
    def blob_fill_zoom(region, dot):
        cx, cy, ax, ay = BRAIN_OVAL
        far = 0.0
        for i in range(72):
            a = i * math.pi / 36.0
            far = max(far, math.hypot(cx + ax * math.cos(a) - dot[0],
                                    cy + ay * math.sin(a) - dot[1]))
        # radius of the solid core of the blob in image pixels
        solid_r = math.sqrt(region[2] * region[3]) * BLOB_SIZE_BOOST * BLOB_RES \
                * BLOB_EDGE_SOLID * (1.0 - BLOB_WOBBLE)
        return far / solid_r

    ## ---- one growing blob layer ----
    def _grow_layer(img, dot, L, z0, z1):
        def fn(trans, st, at):
            t = _grow_t()
            e = t ** GROW_POWER
            el = time.time() - store.grow_t0
            trans.zoom = z0 + (z1 - z0) * e
            trans.rotate = L["sway"] * GROW_WOBBLE * math.sin(el * math.pi / L["sway_t"])
            sq = L["squash"] * GROW_WOBBLE * math.sin(el * math.pi / L["squash_t"])
            trans.xzoom = 1.0 + sq
            trans.yzoom = 1.0 - sq
            trans.alpha = L["alpha"] + (GROW_LAYER_ALPHA_END - L["alpha"]) * e
            return 0 if t < 1.0 else None
        return Transform(img, anchor=(0.5, 0.5), pos=dot, transform_anchor=True, function=fn)

    def _fill_fn(trans, st, at):
        t = _grow_t()
        u = max(0.0, (t - GROW_FILL_START) / max(0.001, 1.0 - GROW_FILL_START))
        u = min(u, 1.0)
        trans.alpha = GROW_FILL_ALPHA * u * u * (3.0 - 2.0 * u)
        return 0 if t < 1.0 else None

    ## ---- the whole masked growth overlay for the chosen region ----
    def make_growth(target):
        for _t, r, _e, _x, tg in BRAIN_LABELS:
            if tg == target:
                region = r
        dot = (int(region[0]), int(region[1]))
        end_zoom = blob_fill_zoom(region, dot) * GROW_OVERFILL
        kids = []
        for i, L in enumerate(BLOB_LAYERS):
            z0 = L["scale"] * BLOB_UP * BLOB_REGION_SCALE.get(target, 1.0)
            kids.append(_grow_layer(REGION_IMAGES[target][i], dot, L, z0, max(z0, end_zoom)))
        kids.append(Transform(Solid(GROW_FILL_COLOR), function=_fill_fn))
        return AlphaMask(Fixed(*kids, xsize=config.screen_width, ysize=config.screen_height),
                        brain_mask())

transform label_fade:
    alpha 0.0
    linear 1.0 alpha 1.0

transform blob_layer(delay=0.0, scale=1.0, sway=6.0, sway_t=2.6,
        breathe=0.04, breathe_t=1.7, squash=0.05, squash_t=2.0, a=0.7):
    transform_anchor True
    anchor (0.5, 0.5)
    zoom (scale * SPREAD_START)
    alpha 0.0
    rotate 0.0
    pause delay
    parallel:
        linear SPREAD_FADE alpha a
    parallel:
        easeout SPREAD_TIME zoom (scale * SPREAD_OVERSHOOT)
        ease SPREAD_SETTLE zoom scale
        block:
            ease breathe_t zoom (scale * (1.0 + breathe))
            ease breathe_t zoom (scale * (1.0 - breathe))
            repeat
    parallel:
        block:
            ease sway_t rotate sway
            ease sway_t rotate (-sway)
            repeat
    parallel:
        block:
            ease squash_t xzoom (1.0 + squash) yzoom (1.0 - squash)
            ease squash_t xzoom (1.0 - squash) yzoom (1.0 + squash)
            repeat

#screen brain_labels():
#    zorder 50
#    fixed at label_fade:
#        for txt, dot, elbow, end_x in BRAIN_LABELS:
#            add Leader([dot, elbow, (end_x, elbow[1])], "#ffffff", 4)
#            add Solid("#ffffff", xysize=(14, 14)) pos (dot[0] - 7, dot[1] - 7)
#            text txt:
#                font BRAIN_FONT
#                size 46
#                color "#ffffff"
#                xpos (elbow[0] + end_x) // 2
#                xanchor 0.5
#                ypos elbow[1] - 10
#                yanchor 1.0

screen brain_labels():
    zorder 50
    modal True        # blocks clicks from reaching anything behind the menu

    default hov = None       # which choice is being hovered
    default chosen = None    # which choice was clicked (None = still choosing)

    fixed at label_fade:
        for txt, region, elbow, end_x, target in BRAIN_LABELS:

            $ dot = (region[0], region[1])
            $ lit = (hov == target) or (chosen == target)
            $ col = LABEL_HOVER if lit else LABEL_COLOR

            # liquid blob highlight while hovering (before a choice is made)
            if hov == target and not chosen:
                for i in range(len(BLOB_LAYERS)):
                    $ L = BLOB_LAYERS[i]
                    add REGION_IMAGES[target][i] at blob_layer(L["delay"], L["scale"] * BLOB_UP * BLOB_REGION_SCALE.get(target, 1.0), L["sway"], L["sway_t"], L["breathe"], L["breathe_t"], L["squash"], L["squash_t"], L["alpha"]):
                        pos dot
                        anchor (0.5, 0.5)

            # line and dot
            add Leader([dot, elbow, (end_x, elbow[1])], col, 4)
            add Solid(col, xysize=(14, 14)) pos (dot[0] - 7, dot[1] - 7)

            # click area 1: the brain region
            button:
                pos (dot[0] - max(region[2], 40), dot[1] - max(region[3], 40))
                xysize (max(region[2], 40) * 2, max(region[3], 40) * 2)
                background None
                sensitive (not chosen)
                hovered SetScreenVariable("hov", target)
                unhovered SetScreenVariable("hov", None)
                action [Function(begin_fill), SetScreenVariable("chosen", target)]

            # click area 2: the text + horizontal line
            button:
                pos (min(elbow[0], end_x), elbow[1] - 60)
                xysize (abs(end_x - elbow[0]), 75)
                background None
                padding (0, 0)
                sensitive (not chosen)
                hovered SetScreenVariable("hov", target)
                unhovered SetScreenVariable("hov", None)
                action [Function(begin_fill), SetScreenVariable("chosen", target)]

                text txt:
                    font BRAIN_FONT
                    size 46
                    color col
                    xalign 0.5
                    ypos 50
                    yanchor 1.0

    #blob that fills up brain
    if chosen:
        add make_growth(chosen)
        timer GROW_TIME action Jump(chosen)
        key "game_menu" action NullAction()
        key "dismiss" action NullAction()

# Jumping to outcomes

label excited:

    jump Excited_A

label secured:

    jump Secured_B

label indifferent:

    jump Indifferent_C

label scared:

    jump Scared_D

