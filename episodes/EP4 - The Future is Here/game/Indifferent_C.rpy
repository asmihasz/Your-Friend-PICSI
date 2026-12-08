label Indifferent_C:

#I aint repeating most of the comments from excited_A: go there for reference

#beg. Scene
    scene bg parkfront
    
    show grechin happy at center, glitch("subtle", "classic", "thick"):
        zoom .4
    g "Indifferent..."

    show grechin worried at center:
        zoom .4
    "You see Grechin come to a sudden realization"
    "but then shrugs off her anxiety."
    g "I guess-"
    g "Yeah I guess there's nothing to worry about"
    g "The future will run its course"
    g "we'll simply stay a part of it."
    g "So-"
    show grechin crying at center:
        zoom .4

    g "I'll see you around" 

    scene bg parkback
    show grechin angry at center:
        zoom .4

    "You and Grechin head to school together." 
    show grechin worried at center:
        zoom .4
    "Then the next day, Grechin sees you on your commute to school"
    show grechin angry2 at center:
        zoom .4 
    "but decides to just walk it alone" 


    scene bg lunch
    show grechin neutral at left:
        zoom .4

    "You continue to see Grechin around school"
    "but decide it's not worth the effort to get closer"
    "You then slowly start noticing everyone around you distancing themselves from one another."
    "The atmosphere is alienating"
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
    f "Welcome back everyone tooooo"
#*Drumroll plays*
    f "Future Time with Frank Times!"
#*5 second silence*
    f "pssssssssst Lindy…"
    f "Lindy play the…"
    f "LINDY YOU BETTER NOT BE SLEEPING AGAIN"
    l "Oh uh" 
    l "my bad-"
    l "uhhh where is it?" 
    l "Oh Here it is"
#*Clap soundtrack plays*
    f "So." 
    f "Everyone here at this school is already feeling excited about the future of AI."
    f "Which is good"
    f "but what I want to know is…"
    f "why?" 
    f "What possibilities are there for this exciting future?"

    label In_mic_choice:
        window hide
        call screen In_mic_choice


    #parameters
    define HOVER_ZOOM       = 1.08      # how much a bubble grows on hover (1.0 = none, 1.15 = a lot)
    define HOVER_TIME       = 0.15      # seconds the grow animation takes
    define BUBBLE_TEXT_SIZE = 34        # text size inside the bubbles
    define BUBBLE_TEXT_COLOR = "#000000"
    define BUBBLE_PAD_X     = 50        # empty space left/right of the text inside a bubble
    define BUBBLE_TEXT_Y    = 0         # nudge text up (negative) or down (positive), in pixels
    define BUBBLE_FONT      = "fonts/garglebold.otf"      # e.g. "fonts/MyFont.ttf", or None for the game's dialogue font


    #bubbles
    define MIC_BUBBLES = [
        ("\"We are already seeing so many new inventions and discoveries, AI might finally cure cancer any day now!\"",
        "images/bubble_left.png",  (44, 284),  (911, 404), (871, 364), (46, 46, 560, 260),  "AA"),

        ("\"AI will exponentially accelerate its own progress. Technological progress will get faster until we witness a new revolution past AI\"",
        "images/bubble_top.png",   (614, 14),  (652, 620), (327, 580), (46, 46, 560, 250),  "BB"),

        ("\"AI will merge with hardware to introduce robots in our day-to-day lives\"",
        "images/bubble_right.png", (927, 284), (911, 404), (40, 364),  (305, 46, 560, 260), "CC"),
    ]

    # Grows the bubble from the tail tip, so the tail stays on the microphone.
    transform bubble_pop(px, py, ax, ay, z):
        transform_anchor True
        anchor (ax, ay)
        pos (px, py)
        linear HOVER_TIME zoom z

    screen In_mic_choice():
        modal True
        default hov = None      # which bubble is hovered (None = nothing)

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

                # the text, placed directly on the bubble body (drawn over the button)
                text txt:
                    font (BUBBLE_FONT or gui.text_font)
                    size BUBBLE_TEXT_SIZE
                    color BUBBLE_TEXT_COLOR
                    xsize (body[2] - 2 * BUBBLE_PAD_X)
                    text_align 0.5
                    pos (body[0] + BUBBLE_PAD_X, body[1] + body[3] // 2 + BUBBLE_TEXT_Y)
                    anchor (0.0, 0.5)

#jumps
    label CA:
        window show
        jump Cancer_AA

    label CB:
        window show
        jump Singularity_AB

    label CC2:
        window show
        jump Robots_AC
