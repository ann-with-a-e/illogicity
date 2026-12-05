# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define c = Character("Captain")
define l = Character("Loner")
define t = Character("Talker")
define m = Character("Mechanic")
define s = Character("Security")
define k = Character("Kara")

label splashscreen:
    scene cover
    with Pause(1)
    show text "{size=120}{color=#d2bfda}We present" with dissolve
    with Pause(2)
    hide text with dissolve
    with Pause(1)
    return

transform captain:
    zoom 2
transform mechanic:
    zoom 1.2
default ma = 0
default ka = 0
default ta = 0
default w = 0
default x = 0
default loop=0
while x == 0:
    label start:
        play music "music.ogg"
    
        scene cell
        "All alone. The dusty light from a hidden ventilator falls on your face."
        "You aren't alone. Who is standing over you?"
        "They LOOK familiar."
        "Perhaps they can help?"

        show captain at topleft
        c"Hello, AJ"
        c"You may find it a little hard to remember things."
        c" That's alright, you're safe here. " 
        c"The explosion you caused almost took you out. What do you remember?"
        "\"I was...going after a bounty?\""
        "\"There was a blast....and a girl!\""
        "\"What happened to her?\""
        "A sudden wave of panic hits you- you feel desperate to know"
        c"SHE'S NO ONE."
        c"Concentrate on recovering. We set off soon"
        "\"...Yes.\""
        c"Very well. Feel free to look around meanwhile"
        hide captain 

        "Something feels off"
        "YAWN."
        "You've just woken up - this is too much to process."
        "Do you want to go back to sleep - or do you want to explore?"

        menu:
            "SLEEEEP":
                jump sleep
            "Explore!":
                jump explore

    label room:
        scene cell
        $ loop+= 1
        if loop==1:
            "SOMETHING feels off"
            "YAWN."
            "You've just woken up - this is too much to process."
            "WAIT. Didn't this just happen?"
        elif loop==2:
            "You'e BACK in the cell? It can't be"
            "Am I stuck in a loop?"
        else:
            "Back in the cell again—loop number [loop]."
            "Another chance to fix this"
        
        "Another day full of mystery, suspense, and strange revelations in the unlikeliest of places."
        "Whew!"
        "What would YOU like to do today?"
        menu:
            "Sleep. YAWN.":
                jump sleep
            "Is that dessert I see there?":
                jump eat
            "Those people seem like they know something.":
                jump socialise
            "I saw someone walking that way.":
                jump investigate

    label sleep:
        scene cell
        "You're slipping away..."

        scene cell
        "No. You're not gonna let this happen."
        "YOU choose what you dream about, tough guy!"
        "You vaguely remember an explosion, a scream, a girl." # order? elements?
        "The girl?"
        "You desperately try to steer your dreams - the only way to understand your past, the key to your future."
        "What do YOU wanna dream about?"
        menu:
            "This ship, how did I end up here?":     # EDIT!
                jump backstory
            "The girl - who is she?":
                jump kara

    label backstory:
        scene black      
        show grass at truecenter
        "A faraway planet. Your erstwhile home."
        "Your figure races through the verdant fields that border your village."
        "You know you're destined for more than this."

        show spaceship at truecenter
        show captain at topleft
        "Suddenly, a spaceship makes a landing."
        "\"A SPACESHIP!\""
        "This is your chance - a chance to finally escape."
        c"Kid - I have a job for you."
        "THIS IS IT!"
        c"We need you do something for us - and fast."
        c"Are you ready to journey to the ends of universe, brave the perils of the murkiest dark holes, stare space in the eye -  the
        excitement of the hunt!"
        menu:
            "YES!!!":
                jump backstory_cont
            "Only if I get to pilot":
                jump bc2

    label bc2:
        hide captain
        c"Ha! Learn to walk before flying lad"
        "The spaceship takes off into the unknown."
        hide spaceship
        

        scene black
        show spaceship at truecenter
        "Thus, the spaceship becomes your second home."
        "It has everything you need - drama, conflict, a neverending supply of candy :)"
        hide spaceship

        show kara at truecenter
        "And well, there's always Kara."
        jump room


    label backstory_cont:
        "YES!!!"

        c"I saw it in your eyes, kid - and if I do say so myself, I'm never wrong."
        "The spaceship takes off into the unknown."
        hide spaceship
        hide captain

        scene black
        show spaceship
        "Thus, the spaceship becomes your second home."
        "It has everything you need - drama, conflict, a neverending supply of candy :)"
        hide spaceship

        show kara at truecenter
        "And well, there's always Kara."
        jump room

    label kara:
        scene black
        $ ka = 1
        
        
        show kara at left
        show tel at right
        "\"Hold on!\", you say,\"Are you sure about this, Kara?\""
        k"AJ - I'll meet you on the other side."
        "NO!"
        k"There's the planet - a hidden world just minutes away. I can make it."
        k"I know I can, you just have to follow"
        "Darling,..."
        "The ship shakes - Kara leaps through the portal"
        hide kara
        "You gear up to jump, but-"
        "You're thrown back into the wall-CRACK you hear something...EXPLODE!?!?"
        scene exp
        "The explosion culminates in a blinding flash."
        "Laughter reverberates around the metallic walls."
        "And then, silence."
        jump room

    label explore:
        scene cell
        menu:
            "Eat - I'm wayyy too hungry for this.":
                jump eat
            "Those people look like they know something.":
                jump socialise
            "I saw someone walking that way.":
                jump investigate

    label eat:
        scene dine
        show coco at left
        show lem at right
        "No way."
        "THEY KNOW WHAT YOUR FAVOURITE SWEET IS!"
        "It's riiiight there."
        "Your mouth waters. You HAVE to eat it."
        "But wait, it's surely poisoned or something - right?"
        "The cake is dripping with chocolate - its sopofiric aroma wafts through your nose."
        "It looks so good I could dieee"
        "But the zesty lemon meringue pie seems to tingle with flavour."
        "It would hit the spot JUST right"
        "Which dessert would you choose?"
        menu:
            "Chocolate cake":
                jump sleep
            "Lemon meringue pie":
                jump investigate

    label socialise:
        scene bgs
        show loner at left
        show talker
        show mechanic at right
        
        "Three people. All staring at you, waiting to see who you choose to talk with."
        "The guy on the left seems to be deep in thought."
        "The woman in the middle is trying so hard to get the guy to talk to her!"
        "Oh, she's a gossip for sure."
        "But that means she knows all the gossip too, right?"
        "And the gal on the right is definitely a mechanic of sorts."
        "Can she fix this problem?"
        "Who would you choose to converse with?"
        menu:
            "The loner, I guess":
                jump loner
            "The talker - I NEED this long convo":
                jump talker
            "The mechanic - she seems competent":
                jump mechanic

    label loner:
        $ ta = 1
        show loner at center
        hide talker 
        hide mechanic 


        "\"Yo\", you say, \"how's it going?\""
        l"Mhm"
        l"Here for the goods, aren't you?"
        "\"Huh?\""
        l"The teleporter"
        "\"Woah, there's a teleporter here?\""
        l"You didn't know?"
        l"And I thought you were the guy they were talking about."
        l"Well, I'll tell you anyway."
        l"There's no one I can talk to around here!"
        l"It's a long story, but the *lowers his voice* Captain got it here."
        l"We aren't supposed to talk about him, but..."
        "\"Go on\""
        l"He brought the entire machine here one day - levitating it with his bare hands"
        l"His face was scarred, scrunched up due to the effort it was causing him"
        l"He dragged an escapee here that day too."
        l"YOU"
        "..."
        l"The vent is your ONLY blind spot. Remember this."
        l"Good day."
        jump room

    label talker:
        show talker at center
        hide loner
        hide mechanic 
        "\"Yo\", you say, \"how's it going?\""
        t"Just lovely , darling."
        "\"Really?\""
        t"Kid, we're trapped."
        "\"..Right?\""
        t"And you know why?"
        "\"Why?\""
        t"It's all cause of THAT guy."
        "\"Who?\""
        t"Oh, him."
        "\"Tell me more!\""
        t"I can't take it anymore!"
        t"He's going to find out!"
        t"I never met you."
        "\"Wait!\""
        t"Bye."
        jump room

    label mechanic:
        $ ma = 1
        show mechanic at truecenter
        hide loner
        hide talker
        "\"Yo\", you say, \"how's it going?\""
        m"Fine, kid. Just fine."
        m"There's no way out of here - and somehow, that relieves me."
        m"I fix the stuff around here - I NEED to spend my days somehow."
        "\"Really? Like what?\""
        m"Y'know, the teleporter!"
        m"I LOVE IT!"
        m"It's the most advanced machine I've ever seen - and that's saying a lot."
        "\"Tell me more.\""
        m"There's nothing to it, really."
        m"Just Einstein-Rosen bridges, quantum gravity, and a bit of tinkering."
        m"I'm THIS close fixing it, just need to connect the red wires."
        m"Can't seem to get to it though :("
        m"Each time, this deja vu hits me. And I'm back in the lounge-its mighty strange"
        m"It's been nice talking to you, kid."
        m"I'mma dip!"
        jump room

    label investigate:
        scene cor
        show security at topright
        show captain at topleft
        "The metallic corridor gleams in the incandescent light."
        "A hunched figure mutters to himself - the security guard."
        "\"Kara\", he says, \"Kara\""
        "On the other side - you see the Captain walking down the corridor. He turns the bend."
        "Where could he be going?"
        "Who would you choose to follow?"
        menu:
            "The captain":
                jump captain
            "The security guard":
                jump security

    label security:
        $ w = 1
        show security
        hide captain
        "The security guard turns around!"
        s"Kid, I need to talk to you."
        s"Kara..."
        "The alarm sounds. You're not supposed to be here!"
        s"There was a message."
        "NEE-NAW"
        "There's only time for one question."
        "What would YOU ask the security guard?"
        menu:
            "Where is she?":
                s"She's in the Gress galaxy, on a faraway planet called Ether."
                "NEE-NAW"
                s"You HAVE to go."
                jump room
            "Is Kara in danger?":
                s"No. But you will be, if you continue to trust that man."
                "NEE-NAW"
                s"You HAVE to go. The Gress Galaxy is where she is."
                jump room

    label captain:
        show captain at truecenter
        hide security
        "You follow the captain down a corridor."
        "He leads you to..."
        "THE TELEPORTER!!!"
        "Your one means of escape."
        "You've got to get to it."
        "But what if he finds you?"
        menu:
            "Go back to the room - you can't take the tension":
                jump room
            "Run for the teleporter":
                jump teleporter

    label teleporter:
        scene black
        show tele at right
        show captain at center
        if ma == 1:
            if ka == 1:
                if w == 1:
                    if ta == 1:
                        "THE VENT! OF COURSE"
                        "The loner was right. You sneak into the vent and drop down."
                        "You're there! And he didn't see you!"
                        "Finally, you can escape!"
                        "Which wires do you connect?"
                        menu:
                            "Red":
                                jump ended
                            "Yellow":
                                jump oops
                            "Blue":
                                jump oops
                            "Green":
                                jump oops
        else:
            jump oops

    label oops:
        show captain at left
        c"I SAW THAT!"
        "NO!"
        c"Kid, I can't let you use the teleporter."
        c"Leave this instant, and maybe I'll go easy on you."
        c"You don't have any business here."
        "Rather, you don't know enough to escape."
        "Find all the clues to use the teleporter! What are you missing?"
        jump room

    label ended:
        
        scene exp
        "You twist the red wires together. Destination!? Gress Galaxy — Planet Ether."
        "The teleporter shudders to life! Behind you, the Captain lunges forward—"
        c "AJ, STOP! You don't know what you're doing!"
        "\"I finally remember EVERYTHING, Captain.\""
        "You leap into the blinding portal just as the time loop shatters behind you."
        scene black
        show grass at truecenter
        show kara at truecenter
        "\"Hallo, Kara\""
        scene cover
        "THE END"
        return

   
