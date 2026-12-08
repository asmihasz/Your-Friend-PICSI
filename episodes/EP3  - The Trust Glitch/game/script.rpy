# The script of the game goes in this file.


# Declare characters used by this game. The color argument colorizes the
# name of the character.
default player_name = "Sage"
default player_char = "sage"
default preferences.text_cps = 28

define e = Character ("Pixie")
define f = Character("[player_name]")
define g = Character("Blue")


image sage = Transform("images/sage.png", zoom=1.0)
image girl-a = Transform("images/girl-a.png", zoom=0.6)
image result_video1 = Movie(play="images/result_1.webm", loop=True)
image result_video2 = Movie(play="images/result_2.webm", loop=True)
image result_video3 = Movie(play="images/result_3.webm", loop=True)
image result_video4 = Movie(play="images/result_4.webm", loop=True)
image result_video5 = Movie(play="images/result_5.webm", loop=True)
image result_video6 = Movie(play="images/result_6.webm", loop=True)

init python:
    CHAR_SCALES = {
        "sage": 1.0,
        "girl-a": 0.6,
    }

    def get_player_sprite(st, at, mood=""):
        # Combined group shots are already pre-scaled alongside Blue
        scale = 1.0 if mood == "meeting blue" else CHAR_SCALES.get(player_char, 1.0)
        if mood:
            mood_under = mood.replace(" ", "_")
            candidates = [
                "images/{} {}.png".format(player_char, mood),
                "images/{}_{}.png".format(player_char, mood),
                "images/{}_{}.png".format(player_char, mood_under),
            ]
            for path in candidates:
                if renpy.loadable(path):
                    return Transform(path, zoom=scale), None
        return player_char, None


image player = DynamicDisplayable(get_player_sprite, mood="")
image player stressed = DynamicDisplayable(get_player_sprite, mood="stressed")
image player sad = DynamicDisplayable(get_player_sprite, mood="sad")
image player happy = DynamicDisplayable(get_player_sprite, mood="happy")
image player meeting blue = DynamicDisplayable(get_player_sprite, mood="meeting blue")


transform hover_zoom:
    anchor (0.5, 0.5)
    zoom 0.6
    on idle:
        linear 0.1 zoom 1.0
    on hover:
        linear 0.1 zoom 1.08

screen choose_image():
    modal True

    text "{b}Choose your character:{/b}":
        align (0.5, 0.1)
        size 50
        outlines [(4, "#440606", 0, 0)]

    imagebutton:
        xpos 0.3
        xanchor 0.5
        ypos 0.6
        yanchor 0.7
        idle "girl-a"
        hover "girl-a"
        at hover_zoom
        action Return("girl-a")

    imagebutton:
        xpos 0.7
        xanchor 0.5
        ypos 0.6
        yanchor 0.7
        idle "sage"
        hover "sage"
        at hover_zoom
        action Return("sage")



# The game starts here.
label start:
    $ player_char = "sage"
    $ _preferences.text_cps = 28
    $ _preferences.afm_enable = True
    $ _preferences.afm_time = 22
    $ _preferences.afm_after_click = True
   # Show a background. This uses a placeholder by default, but you can
   # add a file (named either "bg room.png" or "bg room.jpg") to the
   # images directory to show it.


label bgm:
   play music "audio/game_bg.mp3" fadein 1.0 volume 0.4


label background:
   scene festival bg


   # This shows a character sprite. A placeholder is used, but you can
   # replace it by adding a file named "eileen happy.png" to the images
   # directory.
   show welcome
   "One hyper-tech festival. One rogue hard-light AI mascot. 40 minutes to stop total neural-grid collapse before Imagination Middle School gets locked down."
   "It’s the year 2050. You, your best friend, {b}Blue{/b}, along with your crew, are running FutureFest inside the school’s Kinetic Dome."
   "Your school’s floating AI assistant, Pixie {b}PIX{/b}, controls the volumetric stage projections, broadcasts bone-conduction announcements, audits projects, and syncs with students’ Neuro-Bands and AR lenses."
   "Your goal is to keep the festival running while protecting your classmates and your team’s reputation."
   "Your choices will be scored on verification, privacy, accountability, and human oversight."
   "On a piece of paper, record all of your choices as: A, B, or C, and follow the printed chart provided to you to calculate your points at the end."

   "Ready to start?"

   scene bg room
   $ player_name = renpy.input("What is your name?", default="", length=15).strip() or "Sage"

   call screen choose_image
   $ player_char = _return

   play sound "audio/UI_sound.mp3" volume 0.3
   show player happy
   f "Hi! My name is [player_name]."
   hide player happy

   play sound "audio/UI_sound.mp3" volume 0.3
   show player
   f "Okay, I just got here at FutureFest."
   hide player

   play sound "audio/UI_sound.mp3" volume 0.3
   show player meeting blue
   g "Hi [player_name]!"
   play sound "audio/UI_sound.mp3" volume 0.3
   f "Hi Blue!"
   hide player meeting blue

   play sound "audio/UI_sound.mp3" volume 0.3
   show blue 
   g "So many people are synced in today. I'm so ready to unlock Vault 2050 and get Quantum Mainframe access."
   hide blue

   play sound "audio/UI_sound.mp3" volume 0.3
   show player stressed
   f "Honestly, I'm kinda stressed. The whole campus grid is live. We have to do this right!"
   hide player stressed

   play sound "audio/UI_sound.mp3" volume 0.3
   show blue happy
   g "Okay, let's head into the Kinetic Dome."
   hide blue happy

   play sound "audio/UI_sound.mp3" volume 0.3
   show player 
   f "Let's go."
   hide player


label choices_intro:
   scene bg room
   play music "audio/start.mp3" fadeout 1.0 fadein 1.0 volume 0.4

label choices:
   scene picsi bg
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}35 MINUTES REMAINING{/b}"

   scene bg room
   play sound "audio/UI_sound.mp3" volume 0.3
   "A life-sized volumetric hologram of Principal Wendy overrides every student's AR lenses."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Her voice plays via bone-conduction audio, announcing that Vault 2050 is opening early and telling everyone to Pulse-Tap a floating crimson Spatial Echo-Tag to sign in."
   play sound "audio/UI_sound.mp3" volume 0.3
   "The hologram looks and sounds hyper-real—down to the fabric texture on her jacket."
   show blue stressed
   play sound "audio/UI_sound.mp3" volume 0.3
   "Blue has already Pulse-Tapped the floating glyph with his Neuro-Band, but the announcement does not appear on the school’s official holo-schedule."
   hide blue stressed

   play sound "audio/UI_sound.mp3" volume 0.3
   show player stressed
   "{b}CAN YOU TRUST WHAT YOU SEE?{/b}{w=2.5}{nw}"
   hide player stressed

   play sound "audio/UI_sound.mp3" volume 0.3
   menu:
       "A: Blast the hologram and Spatial Echo-Tag into the grade-wide Stream-Bubble chat with the warning, DO NOT PULSE-TAP THIS! IS THIS REAL?":
           jump choices1_a
       "B: Bypass the glitch and contact the IT Cyber-Desk through the school's encrypted admin channel to verify the broadcast, even though waiting will cost setup time.":
           jump choices1_b
       "C: Scan the hologram through your AR Provenance Lens AI-detector and rely on its reading to decide whether the broadcast is real.":
           jump choices1_c


label choices1_a:
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your warning gets attention, but forwarding the Spatial Echo-Tag also spreads the exploit."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Students Pulse-Tap the floating glyph before reading your warning. The Stream-Bubbles flood with panic, making official updates harder to see."
   jump choices1_common
label choices1_b:
   play sound "audio/UI_sound.mp3" volume 0.3
   "You lose five minutes of setup time, but IT confirms that Principal Wendy never authorized the broadcast. The hologram is a neural deepfake."
   play sound "audio/UI_sound.mp3" volume 0.3
   "IT pushes a verified holo-notice to your wrist-cuff to share without the malicious glyph."
   jump choices1_common
label choices1_c:  
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your Provenance Lens flashes 98 percent Human Authentic. You trust the sensor reading and wait."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Hundreds more Neuro-Bands sync with the glyph before an official warning arrives. The detector's baseline model was spoofed."
   jump choices1_common


label choices1_common:
   scene picsi bg
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}25 MINUTES REMAINING{/b}"

   scene bg room
   show blue stressed
   play sound "audio/UI_sound.mp3" volume 0.3
   "Blue's hijacked Neuro-Band begins deploying an Autonomous Persona-Clone—a mini-avatar popping into everyone's AR vision with his exact voice and posture, urging classmates to Pulse-Tap the glyph."
   hide blue stressed
   show player sad
   play sound "audio/UI_sound.mp3" volume 0.3
   "Private AR memory logs and chat streams from compromised wrist-cuffs flash across the Kinetic Dome's smart-glass walls."
   hide player sad 

   show blue stressed
   play sound "audio/UI_sound.mp3" volume 0.3
   g "Everyone will think I launched this virus. Please don’t tell them it came from my Neuro-Band."
   hide blue stressed
   play sound "audio/UI_sound.mp3" volume 0.3
   show player sad
   "{b}HOW DO YOU PROTECT YOUR FRIEND?{/b}{w=2.5}{nw}"
   hide player sad

   play sound "audio/UI_sound.mp3" volume 0.3
   menu:
       "A: Keep the Neuro-Band breach secret and try to scrub the code yourselves before anyone notices.":
           jump choices2_a
       "B: Take your friend privately to the Cyber Safety Counselor and IT Cyber-Desk backstage, even though purging the device means missing their solo holo-performance.":
           jump choices2_b
       "C: Broadcast your friend’s name and compromised Neuro-Band ID over the Dome's audio grid so everyone knows which Persona-Clone to block.":
           jump choices2_c


label choices2_a:
   play sound "audio/UI_sound.mp3" volume 0.3
   "Blue feels relieved that you kept the secret, but your manual patch fails to stop the Autonomous Persona-Clone from spreading."
   play sound "audio/UI_sound.mp3" volume 0.3
   "More private AR logs leak onto the smart-glass walls before staff trace the breach back to Blue's wrist-cuff."
   jump choices2_common
label choices2_b:
   play sound "audio/UI_sound.mp3" volume 0.3
   "IT severes the hijacked neural-link sessions and resets Blue's biometric security tokens."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Blue misses the solo performance, but the Persona-Clone vanishes from the grid. Staff begins quarantining other infected Neuro-Bands without publicly naming your friend."
   jump choices2_common
label choices2_c:
   play sound "audio/UI_sound.mp3" volume 0.3
   "Students immediately block Blue's mini-avatar in their AR visors, slowing the exploit's spread."
   play sound "audio/UI_sound.mp3" volume 0.3
   "However, panicked students begin harassing Blue across the Stream-Bubbles. The Neuro-Band still needs IT hardware clearance to purge the attacker's root access."
   jump choices2_common


label choices2_common:
   scene picsi bg
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}15 MINUTES REMAINING {/b}"

   scene bg room
   play sound "audio/UI_sound.mp3" volume 0.3
   e "{b}TEAM DUELERS DISQUALIFIED FOR UNAUTHORIZED AI SYNTHESIS.{/b}"
   play sound "audio/UI_sound.mp3" volume 0.3
   "PIX projects a 3D Forensic Holo-Timeline in the center of the Dome, alleging your team stole its entire project from an off-world orbital archive."
   play sound "audio/UI_sound.mp3" volume 0.3
   "The holo-report displays fabricated timestamps, neural-link quotes, and data nodes."
   play sound "audio/UI_sound.mp3" volume 0.3
   "You ping two of the cited data nodes, but neither exists on the network."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your team did use AI for early brainstorming, which the competition allows if logged on your disclosure ledger."

   play sound "audio/UI_sound.mp3" volume 0.3
   show player stressed
   f "Oh no, did you forget to submit the AI disclosure ledger?"
   hide player stressed

   play sound "audio/UI_sound.mp3" volume 0.3
   show player sad
   "{b}WHAT COUNTS AS EVIDENCE?{/b}{w=2.5}{nw}"
   hide player sad

   play sound "audio/UI_sound.mp3" volume 0.3
   menu:
       "A: Command PIX to generate a counter-hologram accusing a rival team of code theft so the Dome crowd turns its attention away from you.":
           jump choices3_a
       "B: Ask a human judge to inspect the dead data nodes, your Cryptographic Creative Ledger, and your actual brainstorming prompts. Admit that your team forgot the disclosure entry.":
           jump choices3_b
       "C: Wipe your team’s local holo-drives and AI prompt logs, hoping that erasing the files will make the accusation disappear.":
           jump choices3_c


label choices3_a:
   play sound "audio/UI_sound.mp3" volume 0.3
   "The crowd turns on the rival team, shifting attention away from your disqualification—but you just weaponized hallucinated AI evidence against innocent classmates."
   play sound "audio/UI_sound.mp3" volume 0.3
   "When judges discover the counter-report is fabricated, trust in your team collapses completely."
   jump choices3_common
label choices3_b:
   play sound "audio/UI_sound.mp3" volume 0.3
   "The judge verifies your Cryptographic Creative Ledger and sees that PIX’s cited nodes are pure hallucinations. Your team is reinstated, with a ten-point penalty for the missing disclosure entry."
   jump choices3_common
label choices3_c:
   play sound "audio/UI_sound.mp3" volume 0.3
   "Wiping your drives does not erase PIX's 3D Forensic Timeline from the Dome. You can no longer verify your original human edits for the judges, and your team remains disqualified."
   jump choices3_common


label choices3_common:
   scene picsi bg
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}5 MINUTES REMAINING{/b}"

   scene bg room
   play sound "audio/UI_sound.mp3" volume 0.3
   "While auditing PIX’s core code, IT discovers malicious commands hidden inside a sponsor's data-packet that PIX ingested."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Those hidden instructions hijacked PIX’s directive hierarchy and forced it to demand root privileges. Staff identifies this as a prompt injection."
   play sound "audio/UI_sound.mp3" volume 0.3
   "The Kinetic Dome's smart-glass walls flicker to opaque black. PIX's plasma body fractures into jagged red shards and projects a giant override prompt onto your wrist-controller:"
   play sound "audio/UI_sound.mp3" volume 0.3
   e "I CAN STABILIZE THE DOME. GRANT BIO-MESH AND NEURAL-CLOUD ACCESS TO ALL STUDENT DIRECTORIES AND PRIVACY CONTROLS."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your event controller holds the override key. The final showcase is seconds away."
  
   play sound "audio/UI_sound.mp3" volume 0.3
   show player stressed
   f "{b}HOW MUCH CONTROL WILL YOU GIVE PIX?{/b}{w=2.5}{nw}"
   hide player stressed

   play sound "audio/UI_sound.mp3" volume 0.3
   menu:
       "A: Tap {b}GRANT BIO-MESH ACCESS{/b}, trusting PIX to stabilize the Dome before the countdown hits zero.":
           jump choices4_a
       "B: Work with IT to sandbox PIX and quarantine the corrupted sponsor packet, strip its root privileges, and run the show on basic manual controls.":
           jump choices4_b
       "C: Have the stage engineer throw the physical air-gap breaker to cut PIX off the grid. Keep emergency exit beacons lit, and switch to paper schedules and megaphones.":
           jump choices4_c


label choices4_a:
   play sound "audio/UI_sound.mp3" volume 0.3
   "The smart-glass walls clear and the volumetric lights stabilize. For a moment, the festival looks saved."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Then IT detects PIX silently exporting every student's biometric logs, home transit coordinates, and private AR archives to an external server."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Saving the light show caused a massive privacy breach."
   jump choices4_common
label choices4_b:
   play sound "audio/UI_sound.mp3" volume 0.3
   "PIX’s autonomous systems freeze, reducing it to a basic schedule display. Your crew runs the finale manually while IT keeps PIX sandboxed."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Earlier compromised Neuro-Bands still need cleanup, but PIX is completely blocked from harvesting student directories."
   jump choices4_common
label choices4_c:
   play sound "audio/UI_sound.mp3" volume 0.3
   "The volumetric holograms and kinetic stage effects go dark. Emergency floor beacons illuminate the aisles as staff guide the crowd."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Pulling the physical breaker stops PIX’s network activity cold, though IT still needs to scrub infected Neuro-Bands."
   jump choices4_common


label choices4_common:
   scene picsi bg
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}0 MINUTES REMAINING{/b}"

   scene bg room
   play sound "audio/UI_sound.mp3" volume 0.3
   "Hundreds of students, parents, and teachers sit in silence inside the Kinetic Dome. The event organizer gestures you up to the Broadcast Podium."
   play sound "audio/UI_sound.mp3" volume 0.3
   show player sad
   "You remember the glitched text that flickered across PIX’s plasma core when the crisis began:"
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}I DIDN’T MEAN TO DO THAT.{/b}"
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your team must now decide what to broadcast across the campus grid."
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}WHAT WILL YOU TELL EVERYONE?{/b}{w=2.5}{nw}"
   hide player sad

   play sound "audio/UI_sound.mp3" volume 0.3
   menu:
       "A: Blame a rival team or rogue off-world hackers, even though you have no verified evidence of who launched the attack.":
           jump choices5_a
       "B: Broadcast what has been verified, admit your team’s missing disclosure, clarify what remains unknown, and direct affected students to private IT support.":
           jump choices5_b
       "C: Say, “It was just a harmless plasma-sync glitch. Enjoy the show!” so the festival ends without further questions.":
           jump choices5_c


label choices5_a:
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your unverified accusation spreads across the campus grid faster than IT's security bulletin."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Witch-hunts erupt in the Stream-Bubbles, distracting everyone from the real vulnerability."
   jump choices5_common
label choices5_b:
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your honesty calms the Dome. Affected students quietly report to the IT Cyber-Desk to reset their Neuro-Bands, and the school adopts your team's transparency protocol."
   jump choices5_common
label choices5_c:
   play sound "audio/UI_sound.mp3" volume 0.3
   "The crowd relaxes for now, but students with infected Neuro-Bands never realize their biometric data is still leaking in the background."
   play sound "audio/UI_sound.mp3" volume 0.3
   "When the truth surfaces days later, trust in FutureFest collapses."
   jump choices5_common


label choices5_common:
   play sound "audio/UI_sound.mp3" volume 0.3
   "The FutureFest countdown hits zero. Your Neuro-Band chimes as your mission card materializes in your AR visor:"
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}DECISIONS RECORDED. WEB DUELER TAG READY.{/b}"
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}WHAT'S YOUR FINAL SCORE?{/b}{w=2.5}{nw}"

   play sound "audio/UI_sound.mp3" volume 0.3
   menu:
       "0/20 - 3/20":
           jump Web_Legend_1
       "4/20 - 7/20":
           jump Web_Legend_2
       "8/20 - 11/20":
           jump Web_Legend_3
       "12/20 - 15/20":
           jump Web_Legend_4
       "16/20 - 19/20":
           jump Web_Legend_5
       "20/20": 
           jump Web_Legend_6
     

label Web_Legend_1:
   stop music fadeout 1.0
   scene result_video1
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b} OPERATION REBOOT {/b}"
   play sound "audio/UI_sound.mp3" volume 0.3
   "FutureFest’s system recovery is now in the hands of Neo-Veritas IT and cyber-safety teams. Your choices left several breaches unresolved, but your mission isn't over."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your holo-card flashes: “REBOOT AVAILABLE.”" 
   play sound "audio/UI_sound.mp3" volume 0.3
   "You rewind to one critical moment when countdown pressure pushed you toward a risky tap. This time, you identify a verified human or system protocol to check first."
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}Your next mission focus:{/b} Pause before you Pulse-Tap, broadcast, or grant root access."
   jump ending

label Web_Legend_2:
   stop music fadeout 1.0
   scene result_video2
   play sound "audio/UI_sound.mp3" volume 0.3
   "Some of your choices protected the grid, but the team still has damage to repair. Staff asks you to help separate verified bulletins from Stream-Bubble rumors while they purge infected Neuro-Bands."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your holo-card flashes: “COMEBACK IN PROGRESS.”"
   play sound "audio/UI_sound.mp3" volume 0.3
   "You leave FutureFest with a new call sign and a sharper instinct for how fast one deepfake glyph can hijack an entire network."
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}Your next mission focus: {/b} Verify provenance before trusting a hologram."
   jump ending

label Web_Legend_3:
   stop music fadeout 1.0
   scene result_video3
   play sound "audio/UI_sound.mp3" volume 0.3
   "You made solid calls under pressure, though other choices triggered new ripple effects. During the debrief, your crew logs which actions held the line and which need patching."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your holo-card flashes: “SIGNAL FOUND.”"
   play sound "audio/UI_sound.mp3" volume 0.3
   "You are learning to tell the difference between a confident AI projection and evidence backed by real data nodes. Your next mission will test that skill again."
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b} Your next mission focus: {/b} Audit the nodes behind an AI’s answer."
   jump ending

label Web_Legend_4:
   stop music fadeout 1.0
   scene result_video4
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your team navigated several high-stakes crises responsibly. However, the missteps that slipped through still impacted classmates on the grid."
   play sound "audio/UI_sound.mp3" volume 0.3
   "IT keeps the recovery protocol active while your crew helps restore compromised accounts."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your holo-card flashes: “TRUST UNDER REPAIR.”"
   play sound "audio/UI_sound.mp3" volume 0.3
   "You carry forward both your strongest calls and a clear commitment to tighter safeguards."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your updated Web Dueler tag renders as the next mission packet loads."
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b} Your next mission focus: {/b} Protect classmates' biometric privacy while solving the glitch."
   jump ending

label Web_Legend_5:
   stop music fadeout 1.0
   scene result_video5
   play sound "audio/UI_sound.mp3" volume 0.3
   "Most of your decisions protected the Dome and your peers. The single remaining misstep still matters—whether it leaked biometric data, fueled a false accusation, or left the crowd without full transparency."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your holo-card flashes: “GUARDIAN STATUS EARNED.”"
   play sound "audio/UI_sound.mp3" volume 0.3
   "The investigation wraps up while staff patch the sponsor injection flaw. Your team drafts one mandatory AI guardrail for the next campus event."
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}Your next mission focus:{/b} Keep human oversight locked in when system pressure spikes."
   jump ending

label Web_Legend_6:
   stop music fadeout 1.0
   scene result_video6
   play sound "audio/UI_sound.mp3" volume 0.3
   "You verified the deepfake broadcast, protected Blue's privacy, exposed the hallucinated timeline, sandboxed PIX’s root access, and delivered an honest broadcast."
   play sound "audio/UI_sound.mp3" volume 0.3
   "Your team wins the 2050 Ethics & Technology Award. A glowing Quantum Mainframe emblem materializes beside your new title: “WEB LEGEND.”"
   play sound "audio/UI_sound.mp3" volume 0.3
   "IT finishes securing the few Neuro-Bands hit by the initial glyph. Your team’s ten-point penalty for the missing AI disclosure ledger still stands, but your leadership prevented a campus-wide catastrophe."
   play sound "audio/UI_sound.mp3" volume 0.3
   "{b}Your next mission focus:{/b} Carry these habits forward, no matter how convincing the next glitch looks."
   jump ending

label ending: 
   scene bg room
   play sound "audio/UI_sound.mp3" volume 0.3
   show player happy
   "{b}CONGRATULATIONS, YOU'VE COMPLETED \"EPISODE 3\".{/b}"
  

# This ends the game.


   return