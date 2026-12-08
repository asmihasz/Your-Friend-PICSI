#wash effect yellow/blue
define WASH_YELLOW = (255, 216, 74)
define WASH_BLUE = (47, 123, 255)
define WASH_COUNT = 3         
define WASH_SIZE = (900, 1700)
define WASH_ALPHA = (0.4, 0.75) #strnth of the wash effect
define WASH_SPEED = 11.0 
define WASH_SEED = 3  
#--crazy math for cloud moving omg its crazy--
init python:
    import math, random, zlib, struct

    def _cloud_png(rgb, name, n=128):
        #soft round glow, white middle, and fading to nothing at the edge
        rows = []
        c = (n - 1) / 2.0
        for y in range(n):
            row = bytearray(b"\x00")
            for x in range(n):
                q = math.hypot(x - c, y - c) / c
                a = 0.0 if q >= 1.0 else (1.0 - q * q) ** 2
                row += bytes((rgb[0], rgb[1], rgb[2], int(255 * a)))
            rows.append(bytes(row))
        raw = b"".join(rows)
        def chunk(t, d):
            return (struct.pack(">I", len(d)) + t + d +
                    struct.pack(">I", zlib.crc32(t + d) & 0xffffffff))
        data = (b"\x89PNG\r\n\x1a\n"
                + chunk(b"IHDR", struct.pack(">IIBBBBB", n, n, 8, 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 6))
                + chunk(b"IEND", b""))
        return im.Data(data, name)

    def make_wash_bg(bg):
        #drifting
        rng = random.Random(WASH_SEED)
        kids = [bg]
        for cname, rgb in (("yellow", WASH_YELLOW), ("blue", WASH_BLUE)):
            img = _cloud_png(rgb, "wash_%s.png" % cname)
            for i in range(WASH_COUNT):
                w = rng.randint(WASH_SIZE[0], WASH_SIZE[1])
                h = int(w * rng.uniform(0.6, 1.0))
                spd = WASH_SPEED * rng.uniform(0.7, 1.3)
                cloud = Transform(img, size=(w, h))
                kids.append(At(cloud, wash_drift(spd, WASH_ALPHA[0], WASH_ALPHA[1])))
        return Fixed(*kids, xsize=config.screen_width, ysize=config.screen_height)

##clouds random logic for drifting to random positions
transform wash_drift(speed=10.0, a_lo=0.22, a_hi=0.5):
    anchor (0.5, 0.5)
    pos (renpy.random.randint(0, 1920), renpy.random.randint(0, 1080))
    alpha a_lo
    parallel:
        block:
            ease renpy.random.uniform(speed * 0.7, speed * 1.3) pos (renpy.random.randint(-200, 2120), renpy.random.randint(-200, 1280))
            repeat
    parallel:
        block:
            ease speed * 0.6 alpha a_hi
            ease speed * 0.6 alpha a_lo
            repeat

##YAY, the actual image set for the wash effect
image bg city_wash = make_wash_bg("bg school_outside")

label Cancer_AA:
    play sound "audio/clapping.mp3"
    show frank neutral at center, glitch("subtle", "classic", "thick"):
        zoom 1.3
    f "A Cure for Cancer!"
    show frank neutral at center:
        zoom 1.3
    f "Wow, talk about optimism" 
    f "But Hey, I like the way you're thinking kid"
    f "We need more visionaries like you" 
    f "Well I won't hold you here for too much longer, you should get back your classes"
    scene bg city_wash with dissolve
    "The school day ends and you step outside."
    "You are greeted with a wash of inspiring yellow and blue."
    scene bg classroom
    "You continue going to your future-thinking classes" 
    "until one day..." 
    "your teacher starts the class off by showing the news."
    scene bg news
    "Breaking News!" 
    "AI has cured cancer!" 
    show PICSI happy at truecenter:
        zoom .3
    "PICSI has just uncovered that their AI has just gone through an extensive process-"
    "and made an intensive treatment for a cancer-ridden patient" 
    show PICSI talking at truecenter
    "This has the potential to save 10 million lives every year!" 
    "We don't…exactly know how it solved cancer yet" 
    "as the AI's treatment process is incredibly complex and personal to the patient" 
    "As scientists attempt to uncover how the treatment works-" 
    "PICSI will open the beta testing up to only those willing to pay a hefty fee."

    scene bg classroom
    "Wow, You were right!" 
    "AI actually found a cure for cancer" 
    "What you thought would gradually become discovered..." 
    "was uncovered overnight!" 
    "But with this news comes uncertainty" 
    "We don't even know yet how AI solved the patient's cancer." 
    show tv_glow at tv_on
    play sound "audio/glitch.mp3"
    show PICSI neutral at tv_center, glitch("subtle", "classic", "thick"):
        zoom .60
    "AI knows something we don't." 
    play sound "audio/glitch.mp3"
    show PICSI sorry at glitch("subtle", "classic", "thick"):
        xalign .6
        yalign .25
    
        
    "This means that AI's knowledge could outgrow ours" 
    "and who knows what that future will look like?"
    show PICSI sorry at glitch("subtle", "classic", "thick"):
        xalign .5
        yalign .325
    #3rd choice for endings
    call ai_future_choice (
    "Accept AI's potential for future, remarkable discoveries.",
    "Reject AI's current path and make sure that before we can utilize an AI discovery, humans must fully understand it first.",
    "ending_AAA", "ending_AAB")

