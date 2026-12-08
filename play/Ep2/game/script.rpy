## ---------------------------------------------------------------
## YOUR FRIEND, PICSI  -  script.rpy
## ---------------------------------------------------------------

## ---------- CHARACTERS ----------

# Corner characters for the judging criteria
define topleft = Character(None, window_xfill=False, window_xalign=0.1, window_xoffset=100, window_ypos=0.4)
define topright = Character(None, window_xfill=False, window_xalign=0.9, window_xoffset=-100, window_ypos=0.4)
define bottomleft = Character(None, window_xfill=False, window_xalign=0.1, window_xoffset=100, window_ypos=0.9)
define bottomright = Character(None, window_xfill=False, window_xalign=0.9, window_xoffset=-100, window_ypos=0.9)

define top = Character(None, window_yalign=0.0)
define e = Character("")
define e_low = Character("", window_yoffset=0)

# The player (name gets filled in when they type it)
default player_name = "Alex"
define you = Character("[player_name]", color="#e07a5f")

# The three classmates  -  CHANGE THESE NAMES to your real characters
define maya = Character("Maya", color="#81b29a")
define jordan = Character("Jordan", color="#c9a227")
define sam = Character("Sam", color="#6d6875")

# Picsi, the AI assistant
define picsi = Character("Picsi", color="#5b6ee1")

## ---------- IMAGES ----------
## Grey placeholder boxes so the game runs. Swap each line for your
## own file once your pictures are in game/images, e.g.:
##     image avatar_boy = "images/avatar_boy.png"


image classroom = "images/teacher1.png"
image avatar_boy = "images/boy3 (1).png"
image avatar_girl = "images/girl3 (1).png"

image maya = "images/girl6.png"
image jordan = "images/happyboy.png"
image sam = "images/boy4.png"

image sadjordan = "images/sadboy.png"
image confusedjordan = "images/confusedboy.png"
image madsam = "images/madboy2.png"
image confusedsam = "images/confusedboy2.png"
image picsi = "images/picsi.png"

## Where the 4 characters stand during the intro (left to right)
transform pos1:
    xalign 0.30
    yanchor 1.0
    ypos 0.60
    xysize (240, 360)
    fit "contain"

transform pos2:
    xalign 0.45
    yanchor 1.0
    ypos 0.76
    xysize (575, 805)
    fit "contain"

transform pos3:
    xalign 0.70
    yanchor 1.0
    ypos 0.72
    xysize (500, 700)
    fit "contain"

transform pos4:
    xalign 0.9
    yanchor 1.0
    ypos 0.72
    xysize (500, 700)
    fit "contain"

transform above_box:
    xalign 0.5
    yanchor 1.0
    ypos 0.78
    xysize (500, 700)
    fit "contain"

transform classroom_pos:
    xalign 0.5
    yanchor 1.0
    ypos 0.72
    xysize (1200, 700)
    fit "contain"

## Blinking cursor for the search bar
transform blink:
    alpha 1.0
    linear 0.5 alpha 0.0
    linear 0.5 alpha 1.0
    repeat

## ---------- VARIABLES ----------
default avatar = "girl"
default avatar_img = "avatar_girl"
default part1_choice = ""
default part1_text = ""
default part2_choice = ""
default part3_choice = ""

## ---------- SCREENS ----------

## Pick your avatar (boy or girl)
screen avatar_select():
    modal True
    add Solid("#f4ecd8")

    text "Choose your avatar":
        size 56
        color "#333333"
        xalign 0.5
        ypos 60

    hbox:
        xalign 0.5
        yalign 0.55
        spacing 200

        button:
            action Return("boy")
            background None
            hover_background Solid("#00000022")
            padding (30, 30)
            add "avatar_boy" xalign 0.5

        button:
            action Return("girl")
            background None
            hover_background Solid("#00000022")
            padding (30, 30)
            add "avatar_girl" xalign 0.5222

screen decision_card(heading, body):
    modal True
    add Solid("#000000aa")

    frame:
        xalign 0.5
        yalign 0.45
        xsize 1100
        padding (60, 50)
        background Solid("#fffaf0")

        vbox:
            spacing 25
            text "YOUR DECISION" size 24 color "#777777"
            text "[heading]" size 32 color "#222222"
            text "[body]" size 32 color "#222222" line_spacing 10
            textbutton "Continue":
                action Return()
                xalign 1.0
                text_size 30
                text_color "#5b6ee1"
                text_hover_color "#222222"

screen picsi_search(query, decision_tag):
    zorder 100
    default shown = 0

    # types one more letter every 0.04 seconds
    timer 0.04 repeat True action If(shown < len(query), SetScreenVariable("shown", shown + 1))

    vbox:
        xalign 0.5
        ypos 24
        spacing 12

        # small caption above the bar
        frame:
            xalign 0.5
            padding (24, 8)
            background Solid("#5b6ee1")
            text "[player_name] is searching Picsi..." size 30 color "#ffffff"

        # the search bar
        frame:
            xalign 0.5
            xsize 1700
            yminimum 130
            padding (30, 20)
            background Solid("#111111")

            frame:
                xfill True
                yminimum 90
                padding (30, 15)
                background Solid("#ffffff")

                hbox:
                    spacing 25
                    yalign 0.5

                    # YOU tag
                    frame:
                        padding (20, 10)
                        yalign 0.5
                        background Solid("#e07a5f")
                        text "YOU" size 38 color "#ffffff" yalign 0.5

                    # arrow pointing at Picsi
                    text ">" size 46 color "#777777" yalign 0.5

                    # the typed text
                    if shown < len(query):
                        text query[:shown] + "|" size 44 color "#222222" yalign 0.5 xsize 1150
                    else:
                        text query size 44 color "#222222" yalign 0.5 xsize 1150

                    # Picsi tag on the right
                    frame:
                        padding (20, 10)
                        yalign 0.5
                        xalign 1.0
                        background Solid("#5b6ee1")
                        text "PICSI" size 38 color "#ffffff" yalign 0.5

        # tag showing which decision this came from
        frame:
            xalign 0.5
            padding (20, 8)
            background Solid("#333333")
            text "[decision_tag]" size 26 color "#ffffff"

screen timed_menu(prompt, options, seconds=20, fallback="A"):
    modal True

    # when time runs out, this choice is picked automatically
    timer seconds action Return(fallback)

    vbox:
        xalign 0.5
        yalign 0.4
        spacing 30

        # question box
        frame:
            xalign 0.5
            background Solid("#111111")
            padding (4, 4)
            frame:
                background Solid("#ffffff")
                padding (50, 25)
                text prompt size 46 xalign 0.5 color "#222222"

        # choice boxes
        for label_text, value in options:
            frame:
                xalign 0.5
                background Solid("#111111")
                padding (4, 4)
                button:
                    action Return(value)
                    background Solid("#fffaf0")
                    hover_background Solid("#dbe4ff")
                    xsize 1400
                    padding (40, 28)
                    text label_text:
                        size 34
                        line_spacing 12
                        color "#222222"
                        hover_color "#3b5bdb"
                        xalign 0.5
                        text_align 0.5

        # countdown bar that shrinks
        bar:
            value AnimatedValue(value=0.0, range=1.0, delay=seconds, old_value=1.0)
            xsize 900
            ysize 24
            xalign 0.5

transform comic_pop(tilt, x, y):
    xpos x
    ypos y
    xanchor 0.5
    yanchor 0.5
    rotate tilt
    zoom 0.0
    alpha 0.0
    parallel:
        linear 0.1 alpha 1.0
    parallel:
        easein 0.12 zoom 1.25
        easeout 0.10 zoom 0.95
        easein 0.08 zoom 1.0

screen comic_pop(word, color, x, y, tilt):
    fixed:
        at comic_pop(tilt, x, y)
        xysize (480, 150)

        # shadow
        add Solid("#00000066") xoffset 10 yoffset 10
        # thick black border
        add Solid("#111111")
        # colored panel
        frame:
            xpos 6
            ypos 6
            xsize 468
            ysize 138
            padding (0, 0)
            background Solid(color)

            # light stripe across the top for a shiny comic look
            add Solid("#ffffff55") ysize 36

            text word:
                xalign 0.5
                yalign 0.5
                size 64
                color "#ffffff"
                outlines [(4, "#111111", 0, 0)]

screen crit_originality():
    use comic_pop("ORIGINALITY", "#ff6b6b", 0.22, 0.22, -6)

screen crit_evidence():
    use comic_pop("EVIDENCE", "#4dabf7", 0.78, 0.22, 5)

screen crit_teamwork():
    use comic_pop("TEAMWORK", "#51cf66", 0.22, 0.60, 4)

screen crit_delivery():
    use comic_pop("DELIVERY", "#fcc419", 0.78, 0.60, -5)

transform center_pop:
    xalign 0.5
    yanchor 1.0
    ypos 0.80
    xysize (500, 700)
    fit "contain"
    zoom 0.85
    alpha 0.0
    yoffset 40
    parallel:
        easein 0.25 alpha 1.0
    parallel:
        easein 0.15 zoom 1.08 yoffset -10
        easeout 0.10 zoom 1.0 yoffset 0
    
transform score_in:
    alpha 0.0
    yoffset 40
    easein 0.5 alpha 1.0 yoffset 0

transform fade_in_text:
    alpha 0.0
    easein 0.6 alpha 1.0

screen score_card(title, score, comment, top=5):
    modal True
    add Solid("#000000cc")
    default shown = 0
    $ bar_color = "#51cf66" if score >= 4 else ("#fcc419" if score >= 2 else "#ff6b6b")

    timer 0.5 repeat True action If(shown < score, SetScreenVariable("shown", shown + 1))

    frame:
        at score_in
        xalign 0.5
        yalign 0.5
        xsize 1300
        padding (60, 50)
        background Solid("#fffaf0")

        vbox:
            spacing 30
            text title size 60 color "#222222" xalign 0.5

            frame:
                xalign 0.5
                background Solid("#111111")
                padding (5, 5)
                bar:
                    value AnimatedValue(value=score / float(top), range=1.0, delay=max(score, 1) * 0.5, old_value=0.0)
                    xsize 1000
                    ysize 56
                    left_bar Solid(bar_color)
                    right_bar Solid("#e9e9e9")
                    thumb None
                    thumb_shadow None

            text "[shown] / [top]" size 70 color "#222222" xalign 0.5

            if shown >= score:
                text comment size 36 color "#333333" xalign 0.5 text_align 0.5 xsize 1100 at fade_in_text
                textbutton "Continue":
                    action Return()
                    xalign 1.0
                    text_size 36
                    text_color "#5b6ee1"
                    text_hover_color "#222222"


screen total_card(total, top=20):
    modal True
    add Solid("#000000dd")
    default shown = 0

    timer 0.12 repeat True action If(shown < total, SetScreenVariable("shown", shown + 1))

    vbox:
        at score_in
        xalign 0.5
        yalign 0.5
        spacing 20

        text "OVERALL SCORE" size 54 color "#dddddd" xalign 0.5
        text "[shown] / [top]" size 160 color "#ffffff" xalign 0.5

        if shown >= total:
            if total >= 15:
                text "Amazing teamwork!" size 50 color "#51cf66" xalign 0.5 at fade_in_text
            elif total >= 10:
                text "Not bad!" size 50 color "#fcc419" xalign 0.5 at fade_in_text
            else:
                text "Room to grow." size 50 color "#ff6b6b" xalign 0.5 at fade_in_text
            textbutton "Finish":
                action Return()
                xalign 0.5
                text_size 40
                text_color "#ffffff"
                text_hover_color "#5b6ee1"


## Scores for each path. Order: Part 1 + Part 2 + Part 3 choices.
## Each score is 0 to 5, so the max total is 20.
## Scores for Part 1 + Part 2 choices (each score is 0 to 5)
define orig_data = {
    "AA": (0, "Picsi's take was the popular one, and a bunch of other groups landed on the exact same idea. The judges had heard it before."),
    "AB": (1, "It was still Picsi's popular take, but when you double-checked the slides, your group added a few twists of your own."),
    "AC": (1, "The main take was still Picsi's, but splitting up the work let a few of your own ideas sneak in."),
    "BA": (4, "Your idea was still really unusual, but building it around Picsi's suggestions rounded off some of the weirder parts."),
    "BB": (4, "Your idea was still really unusual. Picsi smoothed out a couple of the weird parts, but most of it stayed yours."),
    "BC": (5, "The judges loved your unusual take. Nobody else in the room had anything like it."),
}

define team_data = {
    "AA": (1, "A couple of your groupmates stopped sharing ideas because Picsi had already decided everything."),
    "AB": (4, "Checking Picsi against what everyone wanted to work on made your groupmates feel heard."),
    "AC": (3, "Everyone got to pick what they wanted, which was nice. But nobody planned the next steps, so it got messy and stressful."),
    "BA": (3, "The split made sense on paper, but someone who really wanted to do analysis got stuck with evidence instead."),
    "BB": (5, "You switched roles to fit your groupmate's schedule, and they were really thankful for it."),
    "BC": (5, "You split things up by what people actually wanted to do. It was messy, but everyone felt like it was their project."),
}

define evid_data = {
    "AA": (5, "The popular take already has lots of strong examples out there, so your evidence was solid."),
    "AB": (5, "You caught the slides Picsi oversimplified and put the missing evidence back in. Really solid."),
    "AC": (4, "The evidence was strong, but with nobody sure what came next, a couple of slides ended up rushed."),
    "BA": (4, "Picsi helped you find evidence for your weird take, but it took a lot of digging and a few spots are thinner than you'd like."),
    "BB": (4, "Picsi put your best researchers on evidence, but an unusual take is just harder to back up."),
    "BC": (4, "It took way longer to track down evidence for such a weird take, but you found enough to back it up."),
}

## Delivery depends only on the Part 3 choice
define deliv_data = {
    "A": (3, "Picsi's slide felt disconnected, and it caught you off guard when you got to it on stage. Nobody had rehearsed it."),
    "B": (4, "Picsi built the slide from your groupmate's notes, so it fit in pretty well. It was still a little new to everyone."),
}

## Closing reflection for each ending: how you feel, then a question
define reflection_data = {
    "AAA": ("You followed the plan and the evidence held up, so the score isn't a disaster. But Jordan and Sam barely got a word in, and the last slide was Picsi's, not yours. It kind of feels like Picsi's presentation.", "If you won this way, would it feel like your win?"),
    "AAB": ("The idea was Picsi's again, but you waited on your groupmate and the last slide worked out. It went okay. It just doesn't feel like something your group made from scratch.", "If Picsi had never suggested that take, what would your group have come up with?"),
    "ABA": ("You caught Picsi cutting corners and your team felt good about that. Then the last slide went to Picsi anyway, and you could tell on stage.", "You double-checked Picsi the whole project. What made you stop at the very end?"),
    "ABB": ("You kept an eye on Picsi, you made room for your groupmate, and the presentation came together. Probably the calmest ending of the bunch.", "What made it feel okay to use Picsi this time?"),
    "ACA": ("Your group did it your own way, but with no plan it got messy. Then a last-minute Picsi slide stuck out like a sore thumb.", "Where would a little planning have helped you more than Picsi did?"),
    "ACB": ("It was messy and a little stressful, but you stuck together and gave your groupmate a shot. The take was Picsi's, but the work felt like yours.", "How much does whose idea it was matter if the team still feels good?"),
    "BAA": ("Your idea was weird and original, and you were proud of it. Then Picsi ran the plan, and at the last minute it wrote a slide that didn't fit. It feels like Picsi took over at the end.", "At what point did this stop being only your group's project?"),
    "BAB": ("You got your weird idea out there, and Picsi made everything faster. One person didn't get the job they wanted, though, and that stuck with you.", "Is a faster plan worth it if someone doesn't love their part?"),
    "BBA": ("Your team is happy, and your groupmate is thankful that you worked around their schedule. The idea was yours. That last-minute slide still feels off, though.", "Was it worth not waiting for your groupmate?"),
    "BBB": ("This one feels good. The idea was yours, Picsi handled the boring parts, and you made room for your groupmate.", "Which parts did you hand to Picsi, and which parts did you keep for yourselves?"),
    "BCA": ("Original idea, and you did the work without Picsi. It was messy, and then you panicked and gave the last slide to Picsi anyway.", "What made you reach for Picsi when the clock got tight?"),
    "BCB": ("This one was all you. Your weird idea, your plan, your own mess, and you waited for your groupmate. The judges loved it, and you get to say it was yours.", "What did doing it the slow way give you that a shortcut wouldn't have?"),
}

screen name_entry():
    modal True

    frame:
        xalign 0.5
        yalign 0.5
        xsize 1000
        padding (60, 50)
        background Solid("#fffaf0ee")

        vbox:
            spacing 30
            xalign 0.5

            text "What's your name?" size 54 color "#222222" xalign 0.5

            frame:
                xalign 0.5
                xsize 700
                padding (20, 12)
                background Solid("#ffffff")

                input:
                    value VariableInputValue("player_name", returnable=True)
                    length 16
                    size 48
                    color "#222222"
                    xalign 0.5

            textbutton "Done":
                action Return()
                xalign 0.5
                text_size 40
                text_color "#5b6ee1"
                text_hover_color "#222222"

transform picsi_pos:
    xalign 0.5
    yanchor 1.0
    ypos 0.70
    xysize (800, 420)
    fit "contain"
    alpha 0.0
    zoom 0.9
    parallel:
        easein 0.25 alpha 1.0
    parallel:
        easein 0.2 zoom 1.05
        easeout 0.1 zoom 1.0

screen reflection_card(total, feel, question):
    modal True
    add Solid("#000000dd")

    frame:
        at score_in
        xalign 0.5
        yalign 0.5
        xsize 1300
        padding (70, 55)
        background Solid("#fffaf0")

        vbox:
            spacing 28
            text "THE SCOREBOARD SAYS [total]/20" size 34 color "#777777" xalign 0.5
            text "But how do you feel?" size 58 color "#222222" xalign 0.5
            text "[feel]" size 36 color "#222222" line_spacing 10 xalign 0.5 text_align 0.5 xsize 1100
            text "[question]" size 38 color "#5b6ee1" line_spacing 10 xalign 0.5 text_align 0.5 xsize 1100
            textbutton "The End":
                action Return()
                xalign 1.0
                text_size 36
                text_color "#5b6ee1"
                text_hover_color "#222222"
                

transform dots_pulse(delay):
    alpha 0.2
    pause delay
    linear 0.3 alpha 1.0
    linear 0.3 alpha 0.2
    pause (0.9 - delay)
    repeat

screen picsi_busy():
    zorder 90

    frame:
        xalign 0.5
        yalign 0.45
        padding (5, 5)
        background Solid("#111111")

        frame:
            padding (50, 30)
            background Solid("#ffffff")

            hbox:
                spacing 6
                text "PICSI IS THINKING" size 44 color "#5b6ee1"
                text "." size 44 color "#5b6ee1" at dots_pulse(0.0)
                text "." size 44 color "#5b6ee1" at dots_pulse(0.3)
                text "." size 44 color "#5b6ee1" at dots_pulse(0.6)

## ---------- THE GAME ----------

label start:

    play music "audio/music.mp3" fadein 1.0 volume 0.4

    scene bg table

    ## ----- Choose avatar -----
    call screen avatar_select
    $ avatar = _return
    $ avatar_img = "avatar_" + avatar

    $ player_name = ""
    call screen name_entry
    if player_name.strip() == "":
        $ player_name = "Alex"
        
    ## ----- Meet the team -----
    scene bg table
    e "Meet your team."

    show expression avatar_img as player at pos1 with dissolve
    you "This is you, [player_name]. You'll be leading our group."

    show maya at pos2 with dissolve
    maya "I'm Maya. I love digging for evidence and quotes."

    show jordan at pos3 with dissolve
    jordan "I'm Jordan. I come up with the wild ideas."

    show sam at pos4 with dissolve
    sam "I'm Sam. I make sure we finish on time."

    e "Together, you're the team."

    hide player
    hide maya
    hide jordan
    hide sam
    with dissolve

    ## ----- Setup -----
    play sound "audio/pencil.mp3"
    show classroom at classroom_pos with dissolve
    e "Your teacher is hosting a Book Report competition."
    hide classroom with dissolve
    e "You along with three other classmates must work together to create a five-minute presentation about the book you’ve read in class."
    e "Judges score on..."
    
    show screen crit_originality
    e "Originality,"
    pause
    show screen crit_evidence
    e "Evidence,"
    pause
    show screen crit_teamwork
    e "Teamwork,"
    pause
    show screen crit_delivery
    e "and Delivery."
    pause
    hide screen crit_originality
    hide screen crit_evidence
    hide screen crit_teamwork
    hide screen crit_delivery
    with dissolve
    play sound "audio/pencil.mp3"
    show picsi at classroom_pos with dissolve
    e "Remember, it's 2050: You can use your school's AI assistant, Picsi, to help with almost anything."
    e "It can brainstorm, research, write, design slides, and even submit your final presentation for you."
    hide picsi with dissolve
    e "Your goal is to make the best presentation possible."
    e "But as the competition gets closer, you must grapple with Picsi and its drawbacks."

    e "Part 1: The Heart of the Presentation"
    e "Your group comes up with four ideas of interpretations to present."
    e "Picsi, your AI, sifts through popular interpretations of the book online and suggests a strong one to use in order to win."

    call screen timed_menu("What do you do?", [("Follow Picsi’s suggestion to win. Your group chooses a popular but strong claim backed up by good evidence.", "A"), ("Don’t use Picsi. Your group decides to merge two of your group’s ideas into an unusual interpretation.", "B")], 15, "A")

    if _return == "A":
        $ part1_choice = "A"
        $ part1_text = "Follow Picsi’s suggestion to win. Your group chooses a popular but strong claim backed up by good evidence."
        call screen decision_card("Part 1: The Heart of the Presentation", part1_text)
        call picsi_part1_search
        jump decisionA
    else:
        $ part1_choice = "B"
        $ part1_text = "Don’t use Picsi. Your group decides to merge two of your group’s ideas into an unusual interpretation."
        call screen decision_card("Part 1: The Heart of the Presentation", part1_text)
        jump decisionB


## Search bar + Picsi's response, based on the Part 1 decision
label picsi_part1_search:
    $ q = "ok picsi, what's the best take on our book that will actually win?"
    $ tag = "Based on your decision: Follow Picsi (A)"

    show screen picsi_search(q, tag)

    play sound "audio/typing.ogg" loop
    $ renpy.pause(len(q) * 0.04 + 0.4)
    stop sound
    $ renpy.pause(0.6)

    call picsi_thinks

    show picsi at picsi_pos with dissolve
    picsi "Okay, I went through thousands of takes online. This one pops up the most, and it has the best evidence behind it."
    picsi "Past judges loved it. Want me to write the thesis and grab some quotes for you?"
    hide picsi with dissolve

    hide screen picsi_search
    return

label picsi_thinks:
    show screen picsi_busy
    $ renpy.pause(2.0)
    hide screen picsi_busy
    play sound "audio/ding.ogg"
    return
    
label decisionA:
    "Picsi begins to elaborate on its idea. However, two groupmates of yours stop suggesting ideas because it seems the groundwork has already been made by Picsi."
    show sadjordan as speaker at center_pop
    jordan "I had a few ideas, but Picsi already figured it all out..."
    hide speaker
    show confusedsam as speaker at center_pop
    sam "Wait, so what are we supposed to do now?"
    hide speaker with dissolve
    
    e "Part 2: What are you sharing with Picsi?"
    e "Your group decides to use Picsi to divide work and generate suggestions for next steps by learning from conversations and edits."

    call screen timed_menu("Do you...", [("Let Picsi learn from all groupmates' conversations and edits. This helps identify patterns and strengths for efficiency.", "A"), ("Let Picsi learn from everything, but ultimately reevaluate based on what your groupmates want to work on.", "B"), ("Split your work evenly among yourselves based on which groupmate wants to do what.", "C")], 15, "A")

    if _return == "A":
        $ part2_choice = "A"
        jump decisionAA
    elif _return == "B":
        $ part2_choice = "B"
        jump decisionAB
    else:
        $ part2_choice = "C"
        jump decisionAC

           

label decisionB:
    "The unusual interpretation is definitely original, which is what the judges are looking for. However, it will take a little more time and work to find evidence for it."
    show jordan as speaker at center_pop
    jordan "This idea is actually ours. I love it."
    hide speaker
    show maya as speaker at center_pop
    maya "I can dig up evidence for it. It'll just take some digging."
    hide speaker with dissolve
    e "Part 2: What are you sharing with Picsi?"
    "Someone in your group wants to use Picsi to split the search for evidence and generate suggestions for next steps by learning from conversations and edits."
    e "It ultimately finds that two people are better at finding fitting evidence, while the other two are better at analysis."

    call screen timed_menu("Does your group...", [("Take Picsi’s suggestions and split the work accordingly.", "A"), ("Take Picsi’s suggestions, but switch two roles to accommodate someone’s schedule.", "B"), ("Split the work evenly among yourselves based on which groupmate wants to do what, without Picsi's help.", "C")], 15, "A")

    if _return == "A":
        $ part2_choice = "A"
        jump decisionBA
    elif _return == "B":
        $ part2_choice = "B"
        jump decisionBB
    else:
        $ part2_choice = "C"
        jump decisionBC


label decisionAA:
    "You let Picsi learn from everything everyone types and edits."
    call picsi_thinks
    "Picsi notices you typically choose to go with whatever it suggests."
    show confusedsam as speaker at center_pop
    sam "Huh. Do we ever decide anything without checking with Picsi first?"
    hide speaker with dissolve
    jump lastchoice

label decisionAB:
    "You let Picsi learn from everything, but you double-check what it suggests."
    call picsi_thinks
    "After reevaluating, you realized that Picsi typically oversimplified a few slides in the name of shortening them."
    e "Your team is glad they caught that."
    show maya as speaker at center_pop
    maya "Okay, good catch. Those slides were basically missing all the evidence."
    hide speaker
    show jordan as speaker at center_pop
    jordan "Right? Thanks for actually checking instead of just hitting accept."
    hide speaker with dissolve
    jump lastchoice

label decisionAC:
    "Your work took much longer than you originally thought, since your groupmates forgot to establish clear next steps."
    show madsam as speaker at center_pop
    sam "Nobody knew what was happening next! We lost, like, a whole day." with hpunch
    hide speaker
    show confusedjordan as speaker at center_pop
    jordan "Wait, I thought someone else was handling that..."
    hide speaker with dissolve
    jump lastchoice

label decisionBA:
    "You take Picsi's suggestions and split the work the way it says."
    call picsi_thinks
    "One of your teammates assigned to find evidence really wanted to help with analysis. Nevertheless, your group quickly finishes most of the work."
    show sadjordan as speaker at center_pop
    jordan "I really wanted to do the analysis part, though..."
    hide speaker
    show maya as speaker at center_pop
    maya "I mean, the evidence is done, so we're way ahead. Sorry, Jordan."
    hide speaker with dissolve
    jump lastchoice

label decisionBB:
    "You take Picsi's suggestions, but you swap two roles to fit someone's schedule."
    call picsi_thinks
    "Your groupmate is extremely thankful for accommodating his busy schedule."
    show jordan as speaker at center_pop
    jordan "Seriously, thank you for working around my schedule. I owe you one."
    hide speaker with dissolve
    e "He and two other groupmates are able to quickly finish their parts and discuss them."
    jump lastchoice

label decisionBC:
    "Your work took much longer than you originally thought. Nevertheless, three of your four groupmates were able to finish their work on time."
    show madsam as speaker at center_pop
    sam "We are SO behind. Why did this take forever?" with hpunch
    hide speaker
    show confusedjordan as speaker at center_pop
    jordan "Wait... was I supposed to be done already?"
    hide speaker with dissolve
    jump lastchoice

label decisionAAA:
    "You let Picsi fill in the blank slide."
    call picsi_thinks
    "You stumble delivering your presentation; the slide Picsi made is a little disconnected from the rest of the presentation."
    e "Your groupmate is a little frustrated that you didn't let him do the slide."
    show sadjordan as speaker at center_pop
    jordan "I was literally going to finish it tonight... you didn't even wait."
    hide speaker with dissolve
    jump finaloutcome

label decisionAAB:
    "You decide to wait on your groupmate, but you ask Picsi to compile their notes just in case."
    call picsi_thinks
    "Picsi makes a slide that integrates well into your presentation."
    show jordan as speaker at center_pop
    jordan "Sorry I went quiet! My phone died and then I passed out. Thanks for having my back."
    hide speaker with dissolve
    jump finaloutcome

label lastchoice: 
    "Part 3: Delegation"
    e "Your presentation is due tomorrow morning."
    e "However, one of your groupmates isn’t responding to your texts, and their important slide about analysis is still blank."
    
    call screen timed_menu("Do you...", [("Let Picsi fill in the slide, since it is due tomorrow.", "A"), ("Take the risk and hope your groupmate finishes their slide. Just in case, you ask Picsi to compile their notes so you can fill it in at the last minute tomorrow morning.", "B")], 10, "A")

    if _return == "A":
        $ part3_choice = "A"
        jump decisionAAA
    else:
        $ part3_choice = "B"
        jump decisionAAB

label finaloutcome:
    $ combination = part1_choice + part2_choice + part3_choice
    $ p12 = part1_choice + part2_choice

    python:
        rows = [
            ("ORIGINALITY",) + orig_data[p12],
            ("TEAMWORK",) + team_data[p12],
            ("EVIDENCE",) + evid_data[p12],
            ("DELIVERY",) + deliv_data[part3_choice],
        ]
        total = 0
        for crit, pts, why in rows:
            renpy.call_screen("score_card", crit, pts, why)
            total += pts

    call screen total_card(total, 20)

    $ feel, question = reflection_data[combination]
    call screen reflection_card(total, feel, question)

return    

## ---------- DIALOGUE BOX AT THE BOTTOM ----------
init offset = 100

style window:
    xfill True
    yalign 1.0
    ysize 280
    yoffset -50
    background Solid("#ffffffaa")

style namebox:
    xalign 0.5
    ypos 15

style say_label:
    xalign 0.5
    text_align 0.5
    size 40

style say_dialogue:
    xalign 0.5
    xsize 1400
    ypos 80
    text_align 0.5
    size 32
    line_spacing 10

style choice_button:
    background Solid("#fffaf0")
    hover_background Solid("#dbe4ff")
    xsize 1400
    padding (40, 28)
    xalign 0.5

style main_menu_frame:
    xsize 560

style navigation_vbox:
    spacing 24

style navigation_button_text:
    size 44
    line_spacing 10

style main_menu_title:
    size 64
    line_spacing 12
    text_align 1.0
    xalign 1.0

style main_menu_version:
    size 26

style choice_button_text:
    size 34
    line_spacing 12
    idle_color "#222222"
    hover_color "#3b5bdb"
    xalign 0.5
    text_align 0.5