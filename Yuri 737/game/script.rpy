# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the characte
define c = Character("canadian plane")
define y = Character("You")     
define u = Character("fighter jets in unison")
define o = Character("fighter jet one")
define t = Character("fighter jet two")
define h = Character("fighter jet three")
define v = Character("voice over the intercom")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # Protagonist: tap air portugal 737 because its a great airline
    #  ___: small plane tbd, the difference in  size is a plot point and its a        doomed yuri route
    # privat jet she's kinda stuck up and rich but secretly very kind and helpful; I;m thinking diana Little witch academia   
    # canadian plane: kinda cute and silly; kaho from there's no freaking way I'll be yyour lover unless....
    #  fighter jets: mean girl polycule

    show eileen happy

    # These display lines of dialogue.

    u "Oh. *you're* here."

    menu:
        "Yeah, it's graduation day, where else would I be?":
            t "I just assumed you wouldn't be graduating."
            jump fight
        "*Ignore them*                                                       ":
            o "Whatever."
            jump leaves
 
    
label fight:

   y "Well that's rude."
   h "Do I look like I care?"
   c "Both of you, please stop!"
   u "Whatever."
   # they leave
   jump leaves 

label leaves:
  v "Can all students please come to the field? Graduation is about to start."
  return
