#---------------------------------------------------------------------------------------
# Name:        Monster
# Purpose:
#
# Author:      annabel ene
#
# Created:     27/11/2026
# Copyright:   (c) annabel ene 2026
# Licence:     <your licence>
#---------------------------------------------------------------------------------------
import random
import time

class Monster:
  def __init__(self, name):
        self.name = name
        self.height = 0.0
        self.speed = 0.0
        self.weight = 0.0
        self.healthPoint = 0.0
        self.currentAttack = 0.0

        def recovery(self):
            fullHealth = self.healthPoint
            self.healthPoint = fullHealth
            print(f"{self.name} restores back to full health")
            print(f"{self.name}ready to battle!")
            return self.healthPoint

# Inherits attributes from SuperClass Monters
        class Vampire(Monster):
            def __init__(self,name):
                super().__init__(self)
                self.name = name
                self.favouriteItem = "blood"
                self.height = 5.6
                self.speed = 20.5
                self.weight = 66.75
                self.healthPoint = 100
                self.powers = ["Fang Attack" , "Hypnosis" , "Mind Control"]
# These our methods/ moves that the monster type Vampire possess
            def fangattack(self):
                self.currentAttack = 10.0
                self.dialogueOne = print("Fang !")
                self.dialogueTwo = print("You no match for my deadly fangs.")

            def hypnosis(self):
                self.currentAttack = 20.5
                self.dialogueOne = print("Hypnosis!")
                self.dialogueTwo = print("Look into my eyes,and give into me")

            def mindcontrol(self):
                self.currentAttack = 50.0
                self.dialogueOne = print("MindWarp !")
                self.dialogueTwo = print("So weak,there no use strugling , \n I am now im possession of your body . Hahaha")

# Allow vampire to transform to bat and unlocks extra powers
        class Bat(Vampire):
            def __init__(self):
                super().__init__(self, name)
                self.height = 3.5
                self.speed = 30.0
                self.weight = 36.70
                self.healthpoints = 150
                self.powers = ["Sonic Scream" , "Stealth"]

            def transform(self):
                self.currentState = "Bat"
                self.dialogue =  print("At last I am free from this cage called flesh,and I rewborn into my true form !")

            def sonicscream(self):
                self.currentAttack = 50.0
                self.dialogue = print("Scream !")

            def stealth(self):
                self.currentAttack = 30.0
                print("stealth !")
                self.dialogue = print("No use trying find me, I am called king of the night for a reason")

        class Goblin(Monster):
            def __init__(self,name):
                super().__init__(self, name)
                self.name = name
                self.height = 7.5
                self.speed = 8.0
                self.weight = 150.9
                self.healthPoint = 100
                self.powers = ["Goblin Burrow" , "Goblin Smash" , "Goblin Strength"]
                self.favouriteItem = "gold"
                self.currentAmount_of_gold = self.currentGold()

            def currentGold(self):
                current_Action = random.choice([0, 1])
                currentAmount = 50

                if current_Action == 1:
                    gold_lost = random.randrange(0,16 , 5)
                    currentAmount -= gold_lost
                else:
                    currentAmount = 50.0
                self.currentAmount_of_gold = currentAmount
                return self.currentAmount_of_gold

            def checkIfshouldSteal(self):

                    if self.currentAmount <= 50.0 :
                        self.newAmount = self.stealGold()
                    else:
                        print(f"{self.name} doesn't feel the need to steal right now")

            def stealGold(self):

                goblinRoll = random.choice([0, 1])  # decides if goblin finds gold or not

                if goblinRoll == 1:
                    second_left = random.randit(5, 15)
                    # creates a timer that counts down after if second, limiting the amount of Gold the goblin can have
                    while second_left > 0:
                       time.sleep(1)   # pauses for one second before continuing
                       second_left -= 1
                       luck = random.randrange(0, 150, 5)
                       self.currentAmount_of_gold += luck

                    return self.currentAmount_of_gold
                    print(f"{self.name} succesfuly stole {self.currentAmount_of_gold} gold nuggets")
                else:
                    print(f"{self.name} was uncessful and found no gold")

            def goblinburrow(self):
               self.currentAttack = 10
               self.dialogueOne = print("Goblin burrow !!")
               self. dialogueTwo = print("Our skills our unmatched for digging skill")

            def goblinsmash(self):
               self.currentAttack = 15
               self.dialogueOne = print("Goblin Smash !! ")
               self.dialogueTwo = print("I will hold untight because your world is about to be shacked")

            def goblinstrength(self):
                self.currentAttack = 30
                self.dialogue = print("I can snap you into half with just a finger !!")

        class Giant(Goblin):
            def __init__(self):
                super().__init__(self)
                self.height = 10.5
                self.speed = 5.5
                self.weight = 200.0
                self.healthPoints = 150
                self.powers = ["Giant Whirlwind" , "Sumo Squash"]
            def transfrom(self):
                self.currentState = "Giant !!!"
                self.dialogue = print("You had the chance to run little fella \n , no more Mr nice Goblin, now you must feel my rath ")

            def giantwhirlwind(self):
                self.currentAttack = 60
                self.dialogueOne = print("Whirlwind !!")
                self.dialogueTwo = print("Not a great day to be out my friend is it . Hahaha !!!")

            def sumosquash(self):
                self.currentAttack = 80
                self.dialogueOne = print("Sumo Squash")
                self.dialogueTwo =  print(" I would squash you like the little bug you are ")

#---------------------------------------------------------------------------
#          SUB - ROUNTINES
#---------------------------------------------------------------------------
def getStartbattle(monster, enemy) :
    first_player = monster
    second_player = enemy

    first_playerHealth = first_player.healthPoint
    second_playerHealth = first_player.healthPoint

    while first_playerHealth >= 5 or second_playerHealth >= 5:
        playerTurn = checkWhoturnIsIt()

        if playerTurn == True:
            firstHealth, secondHealth = getfirstPlayer_Turn(monster, enemy)
            first_playerHealth = firstHealth
            second_playerHealth = secondHealth
        else:
            firstHealth, secondHealth = getsecondPlayer_Turn(monster, enemy)
            first_playerHealth = firstHealth
            second_playerHealth = secondHealth


def gethealthStats(originalHealth, newHealth):
    healthStat = originalHealth - newHealth
    return healthStat

def checkWhoturnIsIt():
    next_turn = random.choice(1,0)

    if next_turn == 1:
        return True
    else:
        return false

def getfirstPlayer_Turn(player, nonplayer, playerH, nonplayerH):
    first_player = player
    second_player = nonplayer
    power_one, power_two , power_three = first_player.powers

    power_one = power_one.replace(" ", "").lower()
    power_two = power_two.replace(" ", "").lower()
    power_three = power_three.replace(" ", "").lower()

    print(f"{monster.name} powers: 1.) {power_one} \n 2.) {power_two} \n 3.) {power_three}")
    firstAttack = input("Choose from the list your move: ")

    originalHealth_one = first_player.healthPoint
    originalHealth_two = second_player.healthPoint


    if firstAttack == power_one:
        attack = first_player.power_one()
        damage = first_player.currentAttack
        event = random.choice([1,0])

        if event == 1:
            second_player.healthPoint -= damage
            first_player.dialogueOne
            first_player.dialogueTwo
        else:
            print("{second_player} doudged attack")
            print("I would leave right  now if I where you, I only fight worthy opponents")
    elif firstAttack == power_two:
        attack = first_player.powertwo()
        damge = first_player.currentAttack
        event = random.choice([1,0])

        if evnet == 1:
            second_player.healthPoint -= damage
            first_player.dialogueOne
            first_player.dilaogueTwo
        else:
            print("{second_player} doudged attack")
            print("I could do way better with my eyes closed, I don't fight weaklings")
    else:
        attack = first_player.powerthree()
        damge = first_player.currentAttack
        event = random.choice([1, 0])

        if event == 1:
            second_player.healthPoint -= damge
            first_player.dilaogueOne
            first_player.dilaogueTwo
        else:
            print("{second_player} doudged attack")
            print("Our you prepared for battle or  you just came here to make me laugh, \n  because your skills our pathetic")


    first_playerHealth = originalHealth_one
    second_playerHealth = gethealthStats(originalHealth_two, second_player.healthPoint)

    return first_playerHealth, second_playerHealth

def getsecondPlayer_Turn(charOne, charTwo, charOneH, charTwoH):
    first_player = charOne
    second_player = charTwo

    first_playerHealth = first_player.healthPoint
    second_playerHealth = first_player.healthPoint

    power_one, power_two , power_three = second_player.powers

    power_one = power_one.replace(" ", "").lower()
    power_two = power_two.replace(" ", "").lower()
    power_three = power_three.replace(" ", "").lower()





#---------------------------------------------------------------------------
#         MAIN PROGRAM
#---------------------------------------------------------------------------
def main():
    print("Welcome to Monster Arcade ")
    character_choice = input("Choose your character \n Vampire or Goblin")

    if character_choice == "vampire":
        monster_name = input("Name your monster:")
        vampire_one = Vampire(monster_name.capitalize())
    elif character_choice == "goblin":
        monster_name = input("Name your monster:")
        goblin_one = Goblin(monster_name.capitalize())
    else:
        print("sorry invalid option")

    print("Battle Begins")
    vampire_health = vampire_one.healthPoint
    goblin_health = goblin_one.healthPoint

    if character_choice == "Vampire":
        print(f"{vampire_one} vs Goblin")
        print(f"{vampire_one} : {vampire_health}")
        print(f"{goblin_one} : {goblin_health}")
    else:
        print(f"{goblin_one} vs Vampire")
        print(f"{vampire_one} : {vampire_health}")
        print(f"{goblin_one} : {goblin_health}")

    print("Fight!!")
    start_fight_with = random.choice([0, 1])

    if start_fight_with == 0:
        monsterIS = vampire_one
        monsterNot = goblin_one

        begin_battle_with = getStartbattle(monsterIS, monsterNot)
    else:
        monsterIS = goblin_one
        monsterNot = vampire_one
        begin_battle_with = getStartbattle(monsterIS, monsterNot)



 if __name__ == '__main__':
    main()














