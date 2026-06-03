class Cricket:
    def __init__(self, player, score):
        self.__player = player
        self.__score = score 

    def info(self):
        print(f"Cricket - player: {self.__player}, Score: {self.__score}")

    def play(self):
        print(f"{self.__player} hits a six!")

    def get_score(self):
        return self.__score
    
    def set_score(self, new_score):
        if new_score >= 0:
            self.__score = new_score
            print(f"Score updated to{self.__score}")
        else:
            print("Score cannot be negative")



class Football:

    def __init__(self, player, score):
        self.__player = player
        self.__score = score 

    def info(self):
        print(f"Football - player: {self.__player}, Score: {self.__score}")

    def play(self):
        print(f"{self.__player} hits a goal!")

    def get_score(self):
        return self.__score
    
    def set_score(self, new_score):
        if new_score >= 0:
            self.__score = new_score
            print(f"Score updated to{self.__score}")
        else:
            print("Score cannot be negative")

c=Cricket("Rohit", 85)

f = Football("Arjun", 2)



for x in (c,f):
    x.info() 
    x.play()

c.__score = 999
print(f"get_score() still shows {c.get_score()}")


print(c.set_score(120))
print(f.set_score(45))


