# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the characte
define c = Character("Air Canada")
define y = Character("You")     
define r = Character("Ryanair 737-MAX")


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg room

    # Protagonist: tap air portugal 737 because its a great airline
    #  ___: small plane tbd, the difference in  size is a plot point and its a        doomed yuri route
    # ryanair- she's kinda stuck up and rich but secretly very kind and helpful; I;m thinking diana Little witch academia   
    #   air canada: kinda cute and silly; kaho from there's no freaking way I'll be yyour lover unless....
    #  

    show eileen happy

    # These display lines of dialogue.

    r "Oh. *you're* here."

    menu:
        "Yeah, it's graduation day, where else would I be?":
            r "I just assumed you wouldn't be graduating."
            jump fight
        "*Ignore her*                                                       ":
            r "Whatever."
            jump leaves
 
    
label fight:

   y "Well that's rude."
   r "Do I look like I care?"
   c "Both of you, please stop!"
   r "Whatever."
   # she leaves
   return

label leaves:
    return
