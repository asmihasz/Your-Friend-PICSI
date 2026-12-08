# The script of the game goes in this file.

define g = Character("GRECHIN", color = "#d27408", what_font="fonts/modernSans.ttf")
image grechin neutral= "images/grechin_neutral.png"
image grechin happy= "images/grechin_happy.png"
image grechin angry= "images/grechin_angry.png"
image grechin angry2= "images/grechin_angry2.png"
image grechin flushed= "images/grechin_flushed.png"
image grechin worried= "images/grechin_worried.png"
image grechin wink= "images/grechin_wink.png"
image grechin crying= "images/grechin_crying.png"

define p = Character("PICSI", color = "#0d0da1", what_font="fonts/GlitchGoblin.otf")
image PICSI neutral= "images/p_neutral.png"
image PICSI happy= "images/p_happy.png"
image PICSI angry= "images/p_angry.png"
image PICSI mad= "images/p_mad.png"
image PICSI talking= "images/p_talking.png"
image PICSI worried= "images/grechin_worried.png"
image PICSI confused= "images/p_confused.png"
image PICSI sorry= "images/p_sorry.png"

define f = Character("FRANK", color = "#4f0202", what_font="fonts/modernSans.ttf")
image frank neutral= "images/frank_neutral.png"

define l = Character("LINDY", color = "#093800", what_font="fonts/modernSans.ttf")

define t = Character("TEACHER", color = "#028b50", what_font="fonts/modernSans.ttf")
image teacher neutral = "images/teacher.png"

image table2 = "images/table2.png"

transform table_pos:
    xalign 0.5
    yalign 1.5
#define glitch_font = "fonts/GlitchGoblin.ttf"

# --DEFININTIONS--
## --- TV screen rectangle in game pixels (x, y, width, height) ---
define TV_X = 573
define TV_Y = 43
define TV_W = 1034
define TV_H = 595

## --TV effect__
define TV_COLOR = "#f2f9ff"        # screen color (slightly cool white)
define TV_SCREEN_ALPHA = 0.95      # how solid the white screen is
define TV_BLOOM_SPREAD = 80        # how far the tight glow reaches past the edges (px)
define TV_BLOOM_BLUR = 40          # softness of that glow
define TV_BLOOM_ALPHA = 0.80
define TV_WALL_SPREAD = 200        # how far the light washes onto the wall (px)
define TV_WALL_BLUR = 100
define TV_WALL_ALPHA = 0.45
define TV_WALL_COLOR = "#bfdcff"   # tint of the light on the wall

init python:
    def _soft_rect(x, y, w, h, color, spread, blur, alpha):
        return Transform(
            Fixed(Solid(color, xsize=w, ysize=h, xalign=0.5, yalign=0.5),
                xsize=w + spread * 2, ysize=h + spread * 2),
            blur=blur, alpha=alpha, pos=(x - spread, y - spread))

    def make_tv_glow():
        return Fixed(
            _soft_rect(TV_X, TV_Y, TV_W, TV_H, TV_WALL_COLOR, TV_WALL_SPREAD, TV_WALL_BLUR, TV_WALL_ALPHA),
            _soft_rect(TV_X, TV_Y, TV_W, TV_H, "#ffffff", TV_BLOOM_SPREAD, TV_BLOOM_BLUR, TV_BLOOM_ALPHA),
            Transform(Solid(TV_COLOR, xsize=TV_W, ysize=TV_H), pos=(TV_X, TV_Y), alpha=TV_SCREEN_ALPHA),
            xsize=config.screen_width, ysize=config.screen_height)

image tv_glow = make_tv_glow()

##flickers on
transform tv_on:
    alpha 0.0
    linear 0.08 alpha 1.0
    linear 0.06 alpha 0.3
    linear 0.08 alpha 1.0
    block:
        ease 1.8 alpha 1.0
        ease 1.8 alpha 0.88
        repeat

transform tv_center:
        xoffset 750      # + = right, - = left   (game pixels at 1920x1080)
        yoffset 200     # - = up,    + = down
#TV DONE

define look_up_transition = PushMove(.3, "pushdown") #starting transition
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

#Blinking Mechanic
image eyelid_top = Solid("#000000", xsize=1920, ysize=540)
image eyelid_bottom = Solid("#000000", xsize=1920, ysize=540)

# transform blink_top:
#     ypos -540
#     # first slower blink
#     easein 0.4 ypos 0
#     pause 0.2
#     easeout 0.5 ypos -300 # half open
#     pause 0.3
#     # second blink
#     easein 0.3 ypos 0
#     pause 0.3
#     easeout 0.4 ypos -540 # full open

# transform blink_bottom:
#     ypos 1080
#     # first slower blink
#     easein 0.4 ypos 540
#     pause 0.2
#     easeout 0.5 ypos 840 # half open
#     pause 0.3
#     # second blink
#     easein 0.3 ypos 540
#     pause 0.3
#     easeout 0.4 ypos 1080 # full open

transform blink_top:
    # Start closed
    ypos 0
    pause 0.5
    #1. slow
    easeout 0.9 ypos -250
    pause 0.4
    # Slam shut
    easein 0.3 ypos 0
    pause 0.5
    #2. heavy 
    easeout 0.7 ypos -320
    pause 0.3
    #shut
    easein 0.25 ypos 0
    pause 0.3
    #3. fast blink
    easeout 0.4 ypos -450
    pause 0.2
    # Quick shut
    easein 0.15 ypos 0
    pause 0.1
    #4 snap
    easeout 0.25 ypos -540

transform blink_bottom:
    #closed
    ypos 540
    pause 0.5
    #1. slow
    easeout 0.9 ypos 790
    pause 0.4
    #. shut
    easein 0.3 ypos 540
    pause 0.5
    #2. slow
    easeout 0.7 ypos 860
    pause 0.3
    #shut
    easein 0.25 ypos 540
    pause 0.3
    #fast
    easeout 0.4 ypos 990
    pause 0.2
    #quick shut
    easein 0.15 ypos 540
    pause 0.1
    #snap open
    easeout 0.25 ypos 1080


transform head_shake:
    subpixel True
    align (0.5, 0.5)
    zoom 1.05
    ease 0.08 xoffset -25
    ease 0.08 xoffset 25
    ease 0.08 xoffset -15
    ease 0.08 xoffset 15
    ease 0.08 xoffset 0
    zoom 1.0
    #base values:
#  ease 0.08 xoffset -25
#  ease 0.08 xoffset 25
#  ease 0.08 xoffset -15
#  ease 0.08 xoffset 15
#  ease 0.08 xoffset 0

#-1st choice-

transform scene_from_center (duration = .6):
    anchor (0.5, 0.5)
    pos (0.5, 0.5)
    zoom 0.0
    easeout duration zoom 1.0


label start:
#--INTRODUCTION--

    #--starting transition--
        window hide
        #$ lock_screen ()     #temp unlock so faster debugging switch to lock later
       
        # Start by looking at the table
        scene bg table: #with dissolve (.5)
            align (0.5, 0.5)
            zoom 1.05
    
        show eyelid_top at blink_top
        show eyelid_bottom at blink_bottom
        $ renpy.pause(5.8)

        # Clean up the eyelid layers
        hide eyelid_top
        hide eyelid_bottom

        show bg table at head_shake
        $ renpy.pause(0.5)

        # Transition up to the TV
        scene bg classroom with look_up_transition
        $ renpy.pause(.4)

        $ unlock_screen ()
        window show
        
        play music "audio/music.mp3" volume 0.8 fadein 2.0

        show teacher neutral at right:
            zoom 1.0
        
        "3 years have passed..."
        "The company behind PICSI has become a world leader in AI."
        show tv_glow at tv_on behind teacher
        show PICSI neutral at tv_center:
            zoom .2
            #xalign 0.5
            #yalign 0.3
        "Finding huge success in schools, the company decided to branch out to other markets."
        show PICSI happy at tv_center:
            zoom .25
            #xalign 0.5
            #yalign 0.3
        "Nowadays you can find PICSI anywhere from grocery stores to real estate agencies."
        "AI is already a part of every field, some more than others."
        "The PICSI company has started to create a bunch of mini Piscis which has exponentially sped up the process of AI development across various industries."
        hide tv_glow
#--SCENE 1--
        
        scene bg parkback

        "On your commute to school, you feel a tap on your shoulder." 

        g "“Hey…”"
        
        scene bg parkfront

        show grechin happy at center:
            zoom .4

        "It's your friend Grechin!"

        g "Remember yesterday when everyone in our class opted to use PICSI on their group projects?" 

        show grechin angry at center:
            zoom .4

        g "Some of the groups put no personal thought into their work"
        g "had PICSI do everything"

        show grechin angry2 at center:
            zoom .4

        g "and still did better than us on the Evidence category"
        g "which…" 

        show grechin neutral at center:
            zoom .4

        g "I know-I know it wasn't the only scoring metric"

        show grechin angry at center:
            zoom .4

        g "but my only role on my team was to gather the evidence, so I can't help but feel a little useless!"
        
        show grechin happy at center:
            zoom .4
        
        g "I still want to be optimistic, you know?"
        
        show grechin neutral at center:
            zoom .4
        
        g "I guess I just want some advice on how I should feel about the future"
        g "with AI technology changing every day and whatenot"

        show grechin worried at center:
            zoom .4
        g "How should I feel?"

        #camera:
        #    matrixcolor InvertMatrix (.5)  
        
        #scene bg fmriscan at scene_from_center 
        #scene black
        #$ lock_screen ()
        #window hide
        
        call brain_transition
        
        #$ unlock_screen ()
        #window show
        
        #camera:
        #   matrixcolor InvertMatrix (0)


# This ends the game.

#return
