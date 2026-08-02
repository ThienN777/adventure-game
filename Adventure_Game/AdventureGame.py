from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import random

#base player stats
health = 20
armor = 0
damage = 5
dodge = 0.1
crit = 0.1
player_class = None


def update_stats():
    global health, armor, damage, dodge, crit
    statLabel.config(text=f"HP: {health} | Armor: {armor} | Dmg: {damage} | Dodge: {dodge * 100}% | Crit: {crit * 100}%")

def type_text(label, text, index=0, speed=50, callback = None):
    if index < len(text):
        label.config(text=label.cget("text") + text[index])
        label.after(speed, type_text, label, text, index + 1, speed, callback)
    elif callback:
        callback()
    else:
        pass
def Ltype_text(label, text, index=0, speed=25, callback = None):
    if index < len(text):
        label.config(text=label.cget("text") + text[index])
        label.after(speed, Ltype_text, label, text, index + 1, speed, callback)
    elif callback:
        callback()
    else:
        pass


name = ""
def startGame(event):
    global name
    name = entryBox.get() #stores the name
    GreetingLabel.destroy()
    entryBox.destroy()
    IntroLabel.destroy()
    resultantLabel.config(bg = "light blue")
    type_text(resultantLabel, f"Hello {name}, click 'START THE GAME' when ready")
    resultantLabel.pack(pady = 0)
    startButton.config(text = "START THE GAME")
    root.after(3000, lambda: startButton.place(relx = 0.5, rely = 0.5, anchor = "center"))
    

def classShowcase():
    startButton.destroy()
    resultantLabel.destroy()
    classLabel.config(
        font = ("Helvetica", 32, "italic"),
        bg = "light blue"
    )
    type_text(classLabel, "Choose your Class")
    classLabel.pack()
    speedImage = Image.open("images/Swift.jpg").resize((200, 100))
    speedImage = ImageTk.PhotoImage(speedImage)
    Speed.image = speedImage
    Speed.place(x = 175 , y= 275, height = 200)
    speedText.config(text = "Speed gives you a chance to dodge attacks, but less health!",
                      font = ("Helvetica", 10, "bold"))
    speedText.place(x = 140, y = 475)
    Speed.config(text = "Speed Class", image = speedImage, 
                 command = lambda: classAssignment("Speed"))
    tankImage = Image.open("images/Strength.jpg").resize((200, 100))
    tankImage = ImageTk.PhotoImage(tankImage)
    Tank.image = tankImage
    Tank.place(x = 550, y = 275, height = 200)
    Tank.config(text = "Tank Class", image = tankImage, 
                    command = lambda: classAssignment("Strength"))
    tankText.config(text = "Tank gives you higher health and armor!",
                         font = ("Helvetica", 10, "bold"))
    tankText.place(x = 550, y = 475)
    strategistImage = Image.open("images/Precisionist.jpg").resize((200, 100))
    strategistImage = ImageTk.PhotoImage(strategistImage)
    Strategist.config(text = "Strategist Class", image = strategistImage, 
                      command = lambda: classAssignment("Strategist"))
    Strategist.image = strategistImage
    Strategist.place(x = 900, y = 275, height = 200)
    strategistText.config(text = "Strategist gives you a higher damage and chance to crit but less health!",
                             font = ("Helvetica", 10, "bold"))
    strategistText.place(x = 875, y = 475)
    update_stats()
    statLabel.place(x = 400, y = 700)



def classAssignment(Class):
    global player_class, health, armor, damage, dodge, crit
    classLabel.destroy()
    Speed.destroy()
    Strategist.destroy()
    Tank.destroy()
    strategistText.destroy()
    tankText.destroy()
    speedText.destroy()
    player_class = Class
    if Class == "Strength":
        health += 5
        armor += 1
        update_stats()
    elif Class == "Speed":
        health -= 5
        dodge += 0.5
        update_stats()
    elif Class == "Strategist":
        health -= 10
        damage += 3
        crit += 0.6
        update_stats()
    room1()

def room1():
    label_1.config(bg = "light blue", font = ("Helvetica", 32, "bold"))
    Pathways.config(bg = "light blue", font = ("Helvetica", 14, "underline"))
    type_text(label_1, "You wake up in a forest, and find 3 pathways", 
              callback=lambda: type_text(Pathways, "Choose Wisely."))
    label_1.pack()
    Pathways.pack()
    PathwayImage = Image.open("images/Pathway.jpg").resize((900, 500))
    PathwayImage = ImageTk.PhotoImage(PathwayImage)
    PathwayImg.image = PathwayImage
    PathwayImg.config(image = PathwayImage, borderwidth = 0)
    leftPath.config(command = lambda: room1Path("Left"))
    centerPath.config(command = lambda: room1Path("Center"))
    rightPath.config(command = lambda: room1Path("Right"))
    root.after(4000, lambda: PathwayImg.pack())
    root.after(5000, lambda: (leftPath.place(x = 140, y = 600, width = 200),
                              centerPath.place(x = 575, y = 600, width = 200),
                              rightPath.place(x = 1100, y = 600, width = 200)))
    
def room1Path(path):
    global damage, armor, dodge
    PathwayImg.pack_forget()
    label_1.destroy()
    leftPath.place_forget()
    rightPath.place_forget()
    centerPath.place_forget()
    Pathways.pack_forget()
    continueButton.config(command = room2)
    if (path == "Left"):
        leftPathImage = Image.open("images/Chest.jpg")
        leftPathImage = ImageTk.PhotoImage(leftPathImage)
        leftPathImg.image = leftPathImage
        leftPathImg.config(image = leftPathImage)
        type_text(leftPathLabel, "You walked down the left path, and found a CHEST!\nYou open it, and find a chestplate inside!",
                  callback = lambda: (continueButton.pack(pady = 30), update_stats()))
        leftPathLabel.pack()
        leftPathImg.pack()
        armor += 2
        
    elif (path == "Center"):
        centerPathImage = Image.open("images/Axe.jpg")
        centerPathImage = ImageTk.PhotoImage(centerPathImage)
        centerPathImg.image = centerPathImage
        centerPathImg.config(image = centerPathImage)
        type_text(centerPathLabel, "You walk down the center path, and find an axe in a tree.\nYou rip it out, and now have the axe!",
                  callback = lambda: (continueButton.pack(pady = 30),update_stats()))
        centerPathLabel.pack()
        centerPathImg.pack()
        damage += 2
        
    else:
        rightPathImage = Image.open("images/Boots.jpg")
        rightPathImage = ImageTk.PhotoImage(rightPathImage)
        rightPathImg.image = rightPathImage
        rightPathImg.config(image = rightPathImage)
        type_text(rightPathLabel, "You walk down the right path, and find a pair of boots on the path.\nYou grab it, and wear them!",
                  callback = lambda: (continueButton.pack(pady = 30),update_stats()))
        rightPathLabel.pack()
        rightPathImg.pack()
        dodge += 0.1
        


def show_riddle():
    label_2.pack_forget()
    trollImg.pack_forget()
    Ltype_text(riddle, "Answer my question and I might let you pass.\n"
                "If a man eats three meals a day he will be full but any less and he will go hungry.\n"
               "If the man eats 3 meals a day for 5 days in a span of two weeks..\n How many days is he hungry?",
               callback = lambda: (leftPath.place(x = 140, y = 600, width = 200),
                              centerPath.place(x = 575, y = 600, width = 200),
                              rightPath.place(x = 1100, y = 600, width = 200)))
    
def showTroll():
    trollImage = Image.open("images/Troll.png")
    trollImage = ImageTk.PhotoImage(trollImage)
    trollImg.image = trollImage
    trollImg.config(bg = "light blue", text = "", image = trollImage, compound = "bottom", font = ("Helvetica", 15))
    trollImg.pack()
    type_text(trollImg, "He won't allow you to cross unless you finish his riddle...",
              callback = lambda: root.after(1500, show_riddle))
    

def room2():
    rightPathImg.pack_forget()
    leftPathImg.pack_forget()
    continueButton.pack_forget()
    centerPathImg.pack_forget()
    leftPathLabel.pack_forget()
    rightPathLabel.pack_forget()
    centerPathLabel.pack_forget()
    label_2.config(bg = "light blue", font = ("Helvetica", 20))
    label_2.pack()
    riddle.config(font = ("Helvetica", 27, "italic"), bg = "light blue")
    riddle.pack()
    Ltype_text(label_2, (
    "After collecting your new equipment, you continue on the path.\n"
    "You get to a bridge and there's a troll!\n"),
    callback = lambda: root.after(1500, showTroll)
    )
    leftPath.config(text = "9", command = lambda: room3("Left"))
    rightPath.config(text = "10", command = lambda: wrong("Right"))
    centerPath.config(text = "7", command = lambda: wrong("Center"))
    
count = 0
def wrong(choice):
    global count
    riddle.pack_forget()
    leftPath.place_forget()
    rightPath.place_forget()
    centerPath.place_forget()
    
    wrongAnswer.config(font = ("Helvetica", 30, "bold"), bg = "light blue")
    wrongAnswer.pack(pady = 200)
    if choice == "Right":
        if (count == 0):
            type_text(wrongAnswer, "You got it wrong.\n"
            "It looks like the troll is losing patience, make this next answer count...",
            callback = lambda: (wrongAnswer.pack_forget(), riddle.pack(),
                            leftPath.place(x = 140, y = 600), centerPath.place(x = 575, y = 600))
            )
            count += 1
        elif (count == 1):
            wrongAnswer.config(text = " ")
            
            Ltype_text(wrongAnswer, "Wrong again. The Troll has lost patience.\n"
                      "You run away as he grazes you with an attack,\n "
                      "but you escape, losing 4 health",
                      callback = lambda: wrongAnswer.after(1500, lambda: (wrongAnswer.pack_forget(), room3("hurt"))))
    else:
        if (count == 0):
            type_text(wrongAnswer, "You got it wrong.\n"
            "It looks like the troll is losing patience.\nMake this next answer count...",
            callback = lambda: (wrongAnswer.pack_forget(), riddle.pack(),
                                    leftPath.place(x = 140, y = 600), rightPath.place(x = 1100, y = 600))
                )
            count += 1
        elif (count == 1):
            wrongAnswer.config(text = " ")
            Ltype_text(wrongAnswer, "Wrong again. The Troll has lost patience.\n"
                        "You run away as he grazes you with an attack,\n "
                        "but you escape, losing 4 health",
                        callback = lambda: wrongAnswer.after(1500, lambda: (wrongAnswer.pack_forget(), room3("hurt"))))


def room3(pathway):
    global health
    if (pathway == "Left"):
        riddle.pack_forget()
        wrongAnswer.pack()
        wrongAnswer.pack_forget()
        correct = Label(root, font = ("Helvetica", 24, "bold"), bg = "light blue")
        correct.pack()
        Ltype_text(correct, "You answered correctly, and the troll lets you pass.",
                  callback = lambda: correct.after(1000, lambda: correct.destroy()))
    if (pathway == "hurt"):
        health -= 4
        update_stats()
    leftPath.place_forget()
    rightPath.place_forget()
    centerPath.place_forget()
    Pathways.config(text = " ")
    label_3.config(bg = "light blue", font = ("Helvetica", 24, "bold"))
    root.after(2000, lambda: type_text(label_3, "You have passed the bridge.\nNow, you are met with 3 more paths.",
                 callback = lambda: type_text(Pathways, "Choose Wisely.")))
    label_3.pack()
    Pathways.pack()
    PathwayImg.pack()
    leftPath.config(text = "Left", command = lambda: room3Path("Left"))
    rightPath.config(text = "Right", command = lambda: room3Path("Right"))
    centerPath.config(text = "Center", command = lambda: room3Path("Center"))
    root.after(5000, lambda: (leftPath.place(x = 140, y = 600, width = 200),
                              centerPath.place(x = 575, y = 600, width = 200),
                              rightPath.place(x = 1100, y = 600, width = 200)))
    

def room3Path(path):
    global crit, armor, health
    leftPath.place_forget()
    rightPath.place_forget()
    centerPath.place_forget()
    Pathways.pack_forget()
    PathwayImg.pack_forget()
    label_3.pack_forget()
    continueButton.config(command = bossRoom)
    if (path == "Left"):
        leftPathImage = Image.open("images/Health Potion.jpg").resize((300, 300))
        leftPathImage = ImageTk.PhotoImage(leftPathImage)
        leftPathImg.image = leftPathImage
        leftPathImg.config(image = leftPathImage)
        leftPathLabel.config(text = "")
        type_text(leftPathLabel, "You walked down the left path, and found a POTION!\nYou consume it, and your health increases!",
                  callback = lambda: (continueButton.pack(pady = 30),update_stats()))
        leftPathLabel.pack()
        leftPathImg.pack()
        health += 5
        
    elif (path == "Center"):
        centerPathImage = Image.open("images/Glasses.jpg").resize((300, 300))
        centerPathImage = ImageTk.PhotoImage(centerPathImage)
        centerPathImg.image = centerPathImage
        centerPathImg.config(image = centerPathImage)
        centerPathLabel.config(text = "")
        type_text(centerPathLabel, "You walk down the center path, and find glasses on the ground.\nYou equip them, and you feel more precise!",
                  callback = lambda: (continueButton.pack(pady = 30),update_stats()))
        centerPathLabel.pack()
        centerPathImg.pack()
        crit += 0.3
        
    else:
        rightPathImage = Image.open("images/Gauntlets.jpg").resize((300, 300))
        rightPathImage = ImageTk.PhotoImage(rightPathImage)
        rightPathImg.image = rightPathImage
        rightPathImg.config(image = rightPathImage)
        rightPathLabel.config(text = "")
        type_text(rightPathLabel, "You walk down the right path, and find a pair of gauntlets on the path.\nYou grab it, and wear them!",
                  callback = lambda: (continueButton.pack(pady = 30),update_stats()))
        rightPathLabel.pack()
        rightPathImg.pack()
        armor += 1
        
def showBear():
    bearImage = Image.open("images/Bear.jpg")
    bearImage = ImageTk.PhotoImage(bearImage)
    bearImg.image = bearImage
    bearImg.config(image = bearImage, text = "", compound = "top", bg = "light blue", font = ("Helvetica", 15, "italic"))
    continueButton.config(command = bossFight)
    type_text(bearImg, "Press CONTINUE to start the boss fight.", callback = lambda: continueButton.pack(pady = (30, 0)))
    bearImg.pack()


def bossRoom():
    rightPathImg.pack_forget()
    leftPathImg.pack_forget()
    centerPathImg.pack_forget()
    continueButton.pack_forget()
    rightPathLabel.pack_forget()
    leftPathLabel.pack_forget()
    centerPathLabel.pack_forget()
    label_boss.config(font = ("Helvetica", 24, "bold"), bg = "light blue")
    label_boss.pack()
    Ltype_text(label_boss, "After collecting some more equipment\nYou head to what seems to be the final room"
                "\nUpon entering, you find yourself face to face with a BEAR", callback = showBear)
    
bossHealth = 30
temp_armor = 0
temp_dodge = 0
def bossFight():
    global bossHealth
    continueButton.pack_forget()
    label_boss.pack_forget()
    bearImg.pack_forget()
    bossHP.pack()
    leftPath.config(text = "Attack", command = lambda: playerAttack(1))
    rightPath.config(text = "Brace", command = lambda: playerAttack(3))
    centerPath.config(text = "Dodge", command = lambda: playerAttack(2))
    
    choose.pack()
    type_text(choose, "Choose your move", callback = lambda: (leftPath.place(x = 140, y = 600, width = 200),
                              centerPath.place(x = 575, y = 600, width = 200),
                              rightPath.place(x = 1100, y = 600, width = 200)))
        

gameOver = False
# code for what happens after player wins
def playerWin():
    global gameOver
    gameOver = True
    player_choose.pack_forget()
    statLabel.place_forget()
    boss_choose.pack_forget()
    bossHP.pack_forget()
    choose.pack_forget()
    leftPath.place_forget()
    rightPath.place_forget()
    centerPath.place_forget()
    winningLabel = Label(root, font = ("Helvetica", 60, "bold"), bg = "light blue")
    winningLabel.place(x = 500, y = 350)
    type_text(winningLabel, "YOU WON!!")
    


# code for what happens after player is defeated
def playerDefeated():
    global gameOver
    gameOver = True
    player_choose.pack_forget()
    statLabel.place_forget()
    boss_choose.pack_forget()
    bossHP.pack_forget()
    choose.pack_forget()
    leftPath.place_forget()
    rightPath.place_forget()
    centerPath.place_forget()
    losingLabel = Label(root, font = ("Helvetica", 60, "bold"), bg = "light blue")
    losingLabel.place(x = 500, y = 350)
    root.after(3000, lambda: type_text(losingLabel, "YOU LOST.."))

# updates boss health after player chooses attack
def playerAttack(choice):
    global bossHealth, health, armor, dodge, temp_armor, temp_dodge
    # Reset temporary buffs
    armor -= temp_armor
    dodge -= temp_dodge
    temp_armor = 0
    temp_dodge = 0
    if_crit = random.random() #float between 0 to 1
    rightPath.config(state = "disabled")
    leftPath.config(state = "disabled")
    centerPath.config(state = "disabled")
    # Apply player move
    if choice == 1:
        if (0 <= if_crit <= crit):
            player_choose.config(text = "")
            player_choose.pack()
            type_text(player_choose, "You critically attacked the bear!")
            bossHealth -= damage * 2
        else:
            player_choose.config(text = "")
            player_choose.pack()
            type_text(player_choose, "You attacked the bear!")
            bossHealth -= damage
        
    elif choice == 2:
        player_choose.config(text = "")
        player_choose.pack()
        type_text(player_choose, "You prepare to dodge!")
        temp_dodge = 0.2
        dodge += temp_dodge
    elif choice == 3:
        player_choose.config(text = "")
        player_choose.pack()
        type_text(player_choose, "You brace for impact!")
        temp_armor = 2
        armor += temp_armor

    bossHP.config(text=f"Boss Health: {bossHealth}")
    update_stats()

    # Check win condition
    if bossHealth <= 0:
        playerWin()
    else:
        root.after(2000, bossAttack)  # Boss attacks after 2 second


# updates player health after boss attacks
def bossAttack():
    choose.pack_forget()
    player_choose.pack_forget()
    boss_choose.pack()
    boss_choose.config(text = "")
    type_text(boss_choose, "Bear's Turn")
    boss_attack = Label(root, font = ("Helvetica", 24), bg = "light blue")
    bearImg.config(text = "")
    bearImg.pack()
    global health, damage, crit, dodge, armor
    choice = random.randint(1, 3)
    if_dodge = random.random()
    if choice == 1: #swipe
        boss_attack.config(text = "")
        bearImg.pack()
        boss_attack.pack()
        if (0 <= if_dodge <= dodge):
            root.after(2000, lambda: type_text(boss_attack, "Bear uses Swipe, but you dodged!", callback = lambda: root.after(1000, lambda: (bearImg.pack_forget(), boss_attack.pack_forget(), update_stats()))))
        else:
            health -= (5 - armor)
            root.after(2000, lambda: type_text(boss_attack, "Bear uses Swipe!", callback = lambda: root.after(1000, lambda: (bearImg.pack_forget(), boss_attack.pack_forget(), update_stats()))))
    elif choice == 2: #kick
        boss_attack.config(text = "")
        bearImg.pack()
        boss_attack.pack()
        if (0 <= if_dodge <= dodge):
            root.after(2000, lambda: type_text(boss_attack, "Bear uses Kick, but you dodged!", callback = lambda: root.after(1000, lambda: (bearImg.pack_forget(), boss_attack.pack_forget(), update_stats()))))
        else:
            health -= (7 - armor)
            root.after(2000, lambda: type_text(boss_attack, "Bear uses Kick!", callback = lambda: root.after(1000, lambda: (bearImg.pack_forget(), boss_attack.pack_forget(), update_stats()))))
    elif choice == 3: #crush
        boss_attack.config(text = "")
        bearImg.pack()
        boss_attack.pack()
        if (0 <= if_dodge <= dodge):
            root.after(2000, lambda: type_text(boss_attack, "Bear uses Crush, but you dodged!", callback = lambda: root.after(1000, lambda: (bearImg.pack_forget(), boss_attack.pack_forget(), update_stats()))))
        else:
            health -= (10 - armor)
            root.after(2000, lambda: type_text(boss_attack, "Bear uses Crush!", callback = lambda: root.after(1000, lambda: (bearImg.pack_forget(), boss_attack.pack_forget(), update_stats()))))
    if health <= 0:
        playerDefeated()
    else:
        root.after(5000, lambda: rerunTurn())

def rerunTurn():
    global gameOver
    if (gameOver == True):
        return
    leftPath.config(state = "normal")
    rightPath.config(state = "normal")
    centerPath.config(state = "normal")
    choose.pack()
    boss_choose.pack_forget()
    


    

#fullscreen options
isFullScreen = True
def toggleFullScreen():
    global isFullScreen
    if (isFullScreen):
        isFullScreen = False
        root.attributes("-fullscreen", False)
    else:
        isFullScreen = True
        root.attributes("-fullscreen", True)




#Boilerplate
root = Tk()
root.title("Adventure Game")
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
root.attributes("-fullscreen", True)
root.geometry(f"{screen_width}x{screen_height}") 
#Two Options to escape full screen (most common ones)
root.bind("<Escape>", lambda e: root.attributes("-fullscreen", False))
root.bind("<F11>", lambda e: toggleFullScreen())



root.configure(bg="light blue")

#Labels
IntroLabel = Label(root, text = "", font = ("Helvetica", 24, "bold"), bg = "light blue")
IntroLabel.pack()
GreetingLabel = Label(root, text = "", bg = "light blue",
                      font = ("Helvetica", 30, "bold"))
type_text(IntroLabel, "Welcome to the Adventure Game!", callback=lambda: type_text(GreetingLabel, "Enter your name."))
GreetingLabel.pack(pady = (100, 0))
strategistText = Label(root)
tankText = Label(root)
speedText = Label(root)
classLabel = Label(root)
label_1 = Label(root)
leftPathLabel = Label(root, font = ("Helvetica", 40), bg = "light blue")
rightPathLabel = Label(root, font = ("Helvetica", 30), bg = "light blue")
centerPathLabel = Label(root, font = ("Helvetica", 35), bg = "light blue")
label_2 = Label(root)
riddle = Label(root)
label_3 = Label(root)
label_boss = Label(root)
Pathways = Label(root)
PathwayImg = Label(root)
resultantLabel = Label(root, font = ("Helvetica", 32, "bold"))
leftPathImg = Label(root)
rightPathImg = Label(root)
centerPathImg = Label(root)
wrongAnswer = Label(root)
statLabel = Label(root, font=("Helvetica", 16), bg="light blue")
trollImg = Label(root)
bearImg = Label(root)
bossHP = Label(root, bg = "light blue", text = f"Boss Health: {bossHealth}", font = ("Helvetica", 20, "bold"))
choose = Label(root, bg = "light blue", font = ("Helvetica", 32, "italic"))
boss_choose = Label(root, bg = "light blue", font = ("Helvetica", 32, "italic"))
player_choose = Label(root, bg = "light blue", font = ("Helvetica", 40, "italic"))


#Entries
entryBox = Entry(root, font = ("Helvetica", 20, "italic"), width = 30)
root.after(3000, lambda: entryBox.pack())
entryBox.bind("<Return>", startGame)


#Buttons
startButton = Button(
        root, 
        padx = 30, 
        pady = 10, 
        font = ("Helvetica", 24, "bold"),
        command = classShowcase
        )
Speed = Button(root, compound = "bottom",
                   font = ("Arial", 24, "italic"),
                   fg = "blue",
                   width = 250)
Tank = Button(root, compound = "bottom",
                      font = ("Arial", 24, "italic"),
                      fg = "purple",
                      width = 250)
Strategist = Button(root, compound = "bottom",
                      font = ("Arial", 24, "italic"),
                      fg = "red"
                      )
leftPath = Button(root, text = "Left Path",
                  font = ("Arial", 24, "italic", "bold"))
rightPath = Button(root, text = "Right Path",
                  font = ("Arial", 24, "italic", "bold"))
centerPath = Button(root, text = "Center Path",
                  font = ("Arial", 24, "italic", "bold"))
continueButton = Button(root, text = "CONTINUE", font = ("Helvetica", 15, "bold"))


root.mainloop()
