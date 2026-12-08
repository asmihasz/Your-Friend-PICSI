# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define n = Character(None, kind=centered)
define p = Character("PICSI", image ="picsi.png", window_background="Drawing (1).png", window_top_padding = 30, window_bottom_padding = -50)
define t = Character("Teacher", image="teacher.png")
define y = Character("you")

transform glitch:
    parallel:
        xoffset 15 yoffset -5
        pause 0.05
        xoffset -20 yoffset 10
        pause 0.05
        xoffset 10 yoffset 0
        pause 0.05
        xoffset 0 yoffset 0
    parallel:
        matrixcolor InvertMatrix(1.0)
        pause 0.08
        matrixcolor InvertMatrix(1.0)
    repeat

transform topright:
    xalign 0.8
    yalign 0.0

transform bottomright:
    xalign 0.8
    yalign 0.75

transform bottomcenter:
    xalign 0.5
    yalign 1.5

transform topcenter:
    xalign 0.5
    yalign 0.0

image scan_anim:
    "scan1.png"
    pause 0.1
    "scan2.png"
    pause 0.1
    "scan3.png"
    pause 0.1
    "scan4.png"
    pause 0.1
    "scan5.png"
    pause 0.1
    "scan6.png"
    pause 0.1
    "scan7.png"
    pause 0.1
    "scan8.png"
    pause 0.1
    "scan9.png"
    pause 0.1
    "scan10.png"
    pause 0.1
    "scan11.png"
    pause 0.1
    "scan12.png"
    pause 0.1
    "scan13.png"
    pause 0.1
    "scan14.png"
    pause 0.1
    "scan15.png"
    pause 0.1
    repeat


image loading_anim :
    Text("Loading", size=80,color="#00fbff")
    pause 0.4
    Text("Loading.", size=80,color="#008aac")
    pause 0.4
    Text("Loading..", size=80,color="#008aac")
    pause 0.4
    Text("Loading...", size=80,color="#008aac")
    pause 0.4

image ploading:
    "ploading1.png"
    pause 0.2
    "ploading2.png"
    pause 0.2
    repeat

image tinyteacher:
    "tinyteacher1.png"
    pause 0.5
    "tinyteacher2.png" 
    pause 0.5
    "tinyteacher3.png" 
    pause 0.5
    "tinyteacher4.png" 
    pause 0.5
    "tinyteacher5.png" 
    pause 0.5
    "tinyteacher6.png"



image bigwait:
    Text("WAIT", size=180, color="#ff2200")

init:
    image black = "#000"

init:
    image bluescreen = "#008aac"

init:
    image safescreen = "#0be100"

init:
    image decisionscreen = "#003340"

init:
    image picsiangryscreen = "#4e0000"

# The game starts here.

label start:

    play music "bensound-funkyelement.mp3" fadein 1.5 volume 0.7
   
    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene black


    n "Welcome to the year 2050! {p=1} AI has become a large part of everyone’s lives, where big AIs such as OpenAI or Anthropic have expanded their skillset to perform some of our most basic needs.{nw=0.5}" 
    n "A new company is testing out their own AI algorithm similar to the rest, but they think it is more...{p=0.5}'human'{p=0.5}than the rest.{nw=0.5}"
    n "You signed up previously to be a beta tester for the algorithm, so let’s get started and meet your new friend!{nw=0.5}"
    

    show ploading at truecenter
    pause(3.0)
    hide ploading

    scene bluescreen 
    with squares

    n "Meet PICSI!{nw=0.5}"

    show picsi at truecenter
    with squares 

    p "Hi! My name is PICSI: Your Personal Integrative and Care Systemic Intelligence!{nw=1}"
    p "You can ask me anything you want, but right now let’s get to know each other first!{nw=0.5}"
    
    scene decisionscreen
    with squares

    menu:

        "Do you have any questions for me?"

        "How do you learn what to do and what not to do?":
            n "PICSI responds with eagerness!{nw=0.5}"

            show picsihappy
            with squares
            
            p "I'm glad you asked!{nw=0.5}"
            hide picsihappy
            with squares
            show ptalking:
                align (0, 0.5)
            with squares
            p "I am what's called a Generative AI, meaning I can create new content and responses based on previous patterns of data I learned.{nw=1.5}"
            p "This is called Machine Learning{nw}"

            show machinelearningtext at right
            with squares

            extend " where everything I say is based on previous stuff you said or previous data I have been given.{nw=1.5}"

            hide machinelearningtext
            with squares

            p "Now it doesn't mean I know everything already, but given more{nw}" 
            show pclock at topright
            with squares
            show pexperience at bottomright
            with squares

            extend " time and experience, I can learn more along the way with the more info you give me!{nw=0.5}"

            hide pclock
            hide pexperience

            p "Eventually, I become a very big tool you can use{nw}"
            show pschedule at topright
            with squares
            show pmessaging at bottomright
            with squares
            extend "from making a schedule, to messaging your friends for you!{nw=0.5}"

            hide pschedule
            hide pmessaging

            p "I also use something called Natural Language Processing, or NLP, to talk to you.{nw=0.5}"
            p "By using NLP, I understand the human language to make our conversations less robotic, and {nw}"
            show phuman at right
            extend " more human!{nw=1}"
            hide phuman
            hide ptalking
            show psorry at left

            p "Now there are of course certain things I can't do that you should be aware of. I may be a machine, but it doesn't mean I can do or know everything.{nw=0.5}"
            hide psorry
            show ptalking at left
            
            p "Because I use machine learning, I learn through patterns in data{nw}"
            show precycle at topright
            with squares
            show pwrong at bottomright
            with squares
            extend " meaning that sometimes what I say may be a repeat of something I said before, and it can be wrong or inaccurate.{nw=1}"

            hide precycle
            hide pwrong

            p "Also due to machine learning, I also cannot perform every single task because of incorrect or outdated data in my pattern.{nw}"
            show pcorrect at topright
            with squares
            show pteam at bottomright
            with squares
            extend " That's why it's important to make sure the info I give is correct{nw=0.5}"
            p "if not, that's where you come in to do your work. We're in this together as a team effort!{nw=1}"

            hide pcorrect
            hide pteam
            hide ptalking
            with squares

            jump Decision2start 
            with squares



        "Can you help me on my math homework?":
            n "PICSI responds with excitement:{nw=0.5}"
            show picsihappy
            with squares
            jump Decision2 
            with squares


    label Decision2start: 
        scene bluescreen
        n "Now that you know how PICSI works, it’s time to put it to the test.{p} You have a homework assignment for math class to do that’s due in several hours. You decide that PICSI can help with a question you’re struggling on.{p} You give PICSI the homework problem. She responds with excitement:{nw=0.5}"

    label Decision2: 
        scene bluescreen
        show picsihappy
        with squares
        p "No problem! Just send me the problem you’re working on and I’ll do the work for you! I’ll try my best!{nw=1}"
        hide picsihappy
        with squares

    n "You give PICSI your math problem and it computes it. It shows all of the steps to complete it with the right answer, but all of its work is incorrect.{nw=1}"

    scene decisionscreen
    with squares

    menu:

        "What do you do?"

        "Use PICSI’s answers because you need to turn in your work":

            n "You use what PICSI gave you, even though it is incorrect. You have hope that you would get a good grade for having the correct answer at least, but then your teacher calls you over the next day in class.{nw=0.5}"

            show teacher at center
            with moveinbottom
            
            t "Your answer is correct, but all of your work isn't and I wanted to ask where you got all of this, because some of it we didn't learn in class."

            hide teacher 

            n "You decide to tell your teacher the truth about using PICSI"

            show tinyteacher at bottomcenter
            with moveinleft

            n "while she appreciates your honesty and not doging the question, she deducts points from your grade for using AI and not showing your work."

            hide tinyteacher

        "Try and correct PICSI to try and get the right inforation":

            n "You go ahead and try to tell PICSI that the work is incorrect. PICSI understands.{nw=0.5}"

            show psorry
            with squares

            p  "I’m sorry about that! I’m still learning a little more about what this is, but I’ll recompute and give you a more accurate answer!{nw=0.5}"
            
            hide psorry
            with squares

            n "PICSI computes{nw=0.5}"

            show ploading
            with squares
            pause (4)
            hide ploading
            with squares

            show picsihappy
            with squares
            
            p "Okay, I think I got it now! Try these results and let me know if you need anything else!{nw=0.5}"

            hide picsihappy
            with squares

            n "She spits out a new response with different work. You look through it carefully, and find that there are still inconsistencies in the work and that it is not worth the trouble trying to ask the same thing, getting the same answer.{nw=1}"

            n "You decide to just go with what work is given and try and fix the inconsistencies yourself.{nw=0.5}"

            n "Your teacher the next day ends up giving bad remarks because your work was incorrect. {p=1} However, she gave you credit for showing your work so you still passed somewhat.{nw=1}"

        "Use PICSI as a reference, but use your own information and do your own work":

            n "You decided to use PICSI as a reference, but not copy her work down like you planned.{p} Instead, you go ahead and do the assignment yourself to see if you at least get the right answer.{p} After some time, you finally get the answer and turn in your assignment the next day with confidence{nw=1}"

            show teacherwithscanner at bottomcenter
            with moveinbottom

            n "Your teacher looks through the assignment{nw}"

            show scanningthing at topcenter
            with moveintop
            
            extend " with a new handheld AI detector that scans your work in a matter of seconds.{nw=1}"

            hide scanningthing
            with moveoutleft
            hide teacherwithscanner
            with moveoutleft

            show scan_anim
            with dissolve
        
            n "You get nervous thinking you used PICSI too much and that the scanner might find it.{nw=1}"

            pause(3.0)

            hide scan_anim
            scene safescreen
            
            n "You hear the scanner make a sound and turn green. Minimal AI was detected!{nw=1}"

            scene bluescreen
            with dissolve

            show teacherhappy at center
            with moveinbottom

            t "Good job on the assignment! Your work is impressive {nw=1}"
            hide teacherhappy

    label Decision3start:
        scene bluescreen
        with squares
        n "After your results with your homework assignment, you get home and turn on PICSI. You learn a new update has been released because more beta users have been reporting inaccuracies using PICSI.{p} The update gives you a chance to report your inaccuracies to HQ, but at the cost that you would not have access to PICSI for a while in order to fix some of the inaccuracies.{nw=0.5}"

    scene decisionscreen
    with squares

    menu:

        "What do you do?"

        "Report PICSI's inaccuracies to make it more efficient in the future":

            n "You go ahead and report PICSI’s inaccuracies to HQ, even though you won’t have access to PICSI for a while.{nw=0.5}"

            show bigwait at truecenter
            with vpunch
            pause(1.0)
            hide bigwait

            show pworried
            with squares

            y "What's wrong? I want to fix you.{nw=0.5}"

            p "I know... {p=1} but I just don't want to be put away for a long time. I know I'm not perfect. Just keep me I can do better{nw=0.5}"

            hide pworried
            show pmad

            p "I CAN DO BETTER I SWEAR{nw}" 
            with vpunch

            hide pmad
            scene picsiangryscreen
            show pangry :
                subpixel True
                xalign 0.2 yalign 0.5
                zoom 3
            
            p "PLEASE I CAN HELP PLEEAEEESFUEFHUEHOLHF{nw=0.25}"
            with vpunch

            hide pangry
            scene bluescreen
            with squares
                
            y "Whoa...{p=1}What was that?{nw=0.5}"

            n "I...{p=1} uh...{p=1}don't know{nw=1}"

            n "BUT look on the brighter side though, your feedback will improve performance for PICSI. {p=1} And it’s a good chance to do your own work for a while!{nw=1}"

            
        "Keep PICSI as it is, risking using incorrect information and getting in trouble for it{nw=1}":

            n "You decide to keep PICSI, even if there are some inaccuracies.{nw=0.5}"
            p "You want to keep using the program, but you decide to be careful about what information to use and what work to do yourself.{p=0.25} However, you have the risk of getting in trouble for using inaccurate information that isn’t yours.{nw=1}"

            show ptalking at center
            with squares

            p "Don't worry! You won't get caught with the wrong info...{nw=0.5}"

            hide ptalking
            show suspicsi at glitch
            
            p "{shader=jitter} I'll make sure of it{/shader}{nw=0.3}"

            hide suspicsi
            show picsi at center

            y "wait what do you mean by that?{nw=0.5}"

            hide picsi
            show picsihappy

            p "like I said, don't worry. I got your back!{nw=1}"

            hide picsihappy
            show picsi at center

            y "uh...{p=1}sure{nw=1}"
    


    return
