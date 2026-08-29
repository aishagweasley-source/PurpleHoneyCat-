# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define c = Character("Crabirina")
define mer1 = Character("Aqua")
define mer2 = Character("Aqua")
define npc = Character("Nana")
image b:
    "crabirina idle1.png"
    zoom 1.15

image humer1:
    "humer 1.png"
    zoom 1.5

image humer2:
    "humer 2.png"
    zoom 1.5

image m1:
    "aqua idle.png"
    zoom 1.5

image m2:
    "aqua talk.png"
    zoom 1.5

image h2:
    "human talk2.png"
    zoom 1.3

image h1:
    "human talk.png"
    zoom 1.3

image wave:
    "wave 1.png"
    zoom 2.2

image wave_f:
    "wave 1.png"
    zoom 2.2

image npc:
    "npc 2.png"
    zoom 1.3

image npc1:
    "npc 1.png"
    zoom 1.3

image npc2:
    "npc 2.png"
    zoom 1.3

    
# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg beach:
        zoom 1.2

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show b at center

    # These display lines of dialogue.

    c "H-hi everybody!, m-m..my name is Crabirina, I go by they/them."

    c "I always see humans running around with their 2 legs"

    c "I wonder what that would feel like!"

    show wave 1 at center with moveinright:
        zoom 2.2
    show b at left
    

    c "Wait... w-what is t-that..?"

    c "AHHHHHH HELPPP, THIS HUGE AHH WAVE!!"

    show wave kidnap at center:
        zoom 2.2

    hide b
    
    c "LET ME GO!!!"

    c "...."

    hide wave kidnap with fade
    jump laut


label laut:
    scene bg sea:
        zoom 1.2

    show b at right with moveinright

    c "ughh... that was so dizzyyy"

    c "Where am i??"

    show m1 at left with fade

    c "....."

    c "uh... who are your?!?"

    show m2 at left

    mer1 " I am the magical mermaid that can turn anything into humanlike things..."

    c "HUUH?!? REALLY...?"
    
    hide m2 at left

    show m1 at left 

    c "AAA MY WISH... PLEASEEEE"

    c "Dear mermaid... pleaseee pleaseee I've always wanted to experience the life on land in the form of human flesh..."

    c "Just give me one day... to become a human..."

    c "i beg you... :((("

    show m2 at left

    mer2 "Hmmm.... i dont know...."

    hide m2 at left
    show m1 at left

    mer1 "Are you worthty enought..?"
 
    hide m1 at left
    show m2 at left

    mer2 "what is your name... young crab..?"

    c " u-uhmm.. my name is C-c.. Crabirina..., I always admire the wind breeze on the beach! "

    mer2 " I guess you are okay..., what do you want to do when you become human?"

    c "uhm... I-i.. I really want to feel the soft squishy sand with human flesh skin..."

    c "I've always wanted to eat ice cream and play volleyball...SIGH..."

    mer2 "Then your wish shall be granted. Now CLOSE your eyes..."
    
    jump nowHuman

label nowHuman:
    scene bg beach:
        zoom 1.2

    show h2 at right with moveinright:
        xzoom -1

    show humer1 at left with moveinleft 

    c "Now I'm a human. Oh my Sea!..."

    c "I can't believe this!"

    show humer2 at left 

    mer2 "Yeahh!! you're finally human!"

    npc "Hey, you! Over there!"

    show npc1 at center

    npc "What are you doing by the beach? Don't go there, you'll drown!!!"

    c "But I'm a cr...okay."

    npc "What's your name?"

    c "I'm...uh...Crabrina."

    npc "Crabrina? Your name's like that but you look like a male."

    hide h2
    show h1 at right:
        xzoom -1

    c "Um. I actually go by THEY/THEM. Don't misPRONOUN me."

    mer2 "Yeah!!!! Just follow what THEY said!!"

    npc "Oh. Sorry."

    npc "Then lets get going!... "

    npc "Ermmm "

    "Everyone" "........."

    npc "... so quite..."
    npc "Ermmmm.... Let's get ice cream!!! "
    
    c "And play volleyball...? "

    "Everyone" "OMGG YASSSS YYAYYY LETS GOO!!!"

    "Everyone" "WHAT A PERFECT DAY!!! :D"

label end:
    show black

    "..." "The end... :)"
    return
