label Excited_A:
#beg. Scene
    scene bg parkfront
    #play sound "audio/clapping.mp3"
    show grechin neutral at center, glitch("subtle", "classic", "thick"):
        zoom .4
    g "Excited..."

    show grechin happy at center:
        zoom .4
    g "You see Grechin crack a smile, and you get the feeling that you gave her the answer that she was looking for."
    g "You know what…"
    g "I think you're right!"

    show grechin flushed at center:
        zoom .4

    g "I should be excited about the future" 

    show grechin happy at center:
        zoom .4

    g "I mean AI has already positively impacted so many communities so I can't wait to see what else we have in store!"

    scene bg parkback

    "You and Grechin head to school together." 
    show grechin wink at center:
        zoom .4
    "Then the next day, Grechin joins in on your commute." 

    scene bg lunch
    show grechin happy at left:
        zoom .4

    "And before you know it"
    "you and Grechin are eating lunch together every day."
    "Your positive energy must be contagious because you slowly start noticing everyone around you—"
    "becoming more excited."
    scene bg hallway
    "Your school starts to notice the students' demand for AI education and curiosity about its future"
    "So it implements some future-thinking classes into the curriculum" 
    "Word of these innovative changes spread" 

    show frank neutral at left:
        zoom 1.5
    
    "and a host from the popular talk show, “Future Time with Frank Times!” decides to come to your school"
    "He's here to interview a student taking a future-thinking class." 

    show grechin happy at right:
        zoom .4

    g "You should do the Interview!"
    
    show grechin wink at right:
        zoom .4   
    g "I think you'll do great"
    f "Oh yes!"
    f "You would be fantastic!"
    "being a little flustered, you agree."
    f "Perfect! Let's get started"
   
    scene bg podcast
    stop music fadeout 2.0
    show frank neutral at center:
        zoom 1.3 #1.3
    hide table2
    show table2 at table_pos:
        zoom .65 #.65
        #xalign 0.5
        #yalign 1
    show microphone:
        zoom .1 #.1
        xalign 0.5
        yalign 0.7
#soundbite for mic starting
    play sound "audio/cough.mp3"
    f "*Clears Throat*"
    f "Welcome back everyone tooooo"
    
#*Drumroll plays*
    play sound "audio/drumroll.mp3"
    f "Future Time with Frank Times!"
    #stop sound "audio/drumming.mp3"
    play sound "audio/crickets.mp3"
    f "....."
#*5 second silence*
    f "pssssssssst Lindy…"
    #stop sound "audio/crickets.mp3"
    f "Lindy play the…"
    f "LINDY YOU BETTER NOT BE SLEEPING AGAIN"
    l "Oh uh" 
    l "my bad-"
    l "uhhh where is it?" 
    l "Oh Here it is"
    play sound "audio/clapping.mp3" volume 0.5

    f "So." 
    

    f "Everyone here at this school is already feeling excited about the future of AI."
    f "Which is good"
    f "but what I want to know is…"
    f "why?" 
    f "What possibilities are there for this exciting future?"

    label mic_choice:
        play music "audio/music.mp3" volume 0.8 fadein 2.0
        window hide
        call screen mic_choice
#--CHOICE--
    #--mic choice--

    # ---------- PARAMETERS (change these) ----------
    define HOVER_ZOOM       = 1.08      # how much a bubble grows on hover (1.0 = none, 1.15 = a lot)
    define HOVER_TIME       = 0.15      # seconds the grow animation takes
    define BUBBLE_TEXT_SIZE = 34        # text size inside the bubbles
    define BUBBLE_TEXT_COLOR = "#000000"
    define BUBBLE_PAD_X     = 50        # empty space left/right of the text inside a bubble
    define BUBBLE_TEXT_Y    = 0         # nudge text up (negative) or down (positive), in pixels
    define BUBBLE_FONT      = "fonts/garglebold.otf"      # e.g. "fonts/MyFont.ttf", or None for the game's dialogue font


    #bubbles
    define MIC_BUBBLES = [
    # left bubble
    ("\"AI will merge with hardware to introduce robots in our day-to-day lives\"",
    "images/bubble_left.png",  (44, 284),  (911, 404), (871, 364), (46, 46, 560, 260),  "CC"),

    # top bubble
    ("\"AI will exponentially accelerate its own progress. Technological progress will get faster until we witness a new revolution past AI\"",
    "images/bubble_top.png",   (614, 14),  (652, 620), (327, 580), (46, 46, 560, 250),  "BB"),

    # right bubble
    ("\"We are already seeing so many new inventions and discoveries, AI might finally cure cancer any day now!\"",
    "images/bubble_right.png", (927, 284), (911, 404), (40, 364),  (305, 46, 560, 260), "AA"),
]

    # Grows the bubble from the tail tip, so the tail stays on the microphone.
    transform bubble_pop(px, py, ax, ay, z):
        transform_anchor True
        anchor (ax, ay)
        pos (px, py)
        linear HOVER_TIME zoom z

    screen mic_choice():
        modal True
        default hov = None # which bubble is hovered (None = nothing)

        for txt, img, cpos, size, tip, body, target in MIC_BUBBLES:

            fixed at bubble_pop(cpos[0] + tip[0], cpos[1] + tip[1], tip[0], tip[1], (HOVER_ZOOM if hov == target else 1.0)):
                xysize size

                add img

                # clickable area = the round body of the bubble (invisible button)
                button:
                    pos (body[0], body[1])
                    xysize (body[2], body[3])
                    background None
                    padding (0, 0)
                    hovered SetScreenVariable("hov", target)
                    unhovered SetScreenVariable("hov", None)
                    action Jump(target)

                # the text placed directly on the bubble body (drawn over the button)
                text txt:
                    font (BUBBLE_FONT or gui.text_font)
                    size BUBBLE_TEXT_SIZE
                    color BUBBLE_TEXT_COLOR
                    xsize (body[2] - 2 * BUBBLE_PAD_X)
                    text_align 0.5
                    pos (body[0] + BUBBLE_PAD_X, body[1] + body[3] // 2 + BUBBLE_TEXT_Y)
                    anchor (0.0, 0.5)
#jumps to next part

    label AA:
        window show
        jump Cancer_AA

    label BB:
        window show
        jump Singularity_AB

    label CC:
        window show
        jump Robots_AC
