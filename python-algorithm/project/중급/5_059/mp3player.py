from time import sleep
import random

class Song:
    def __init__(self, t, s, pt):
        self.title = t
        self.singer = s
        self.playTime = pt

    def printSongInfo(self):
        print(f'Title : {self.title}, Singer : {self.singer}, Play Time : {self.playTime}')


class Player:
    def __init__(self):
        self.songList = []
        self.isLoop = False

    def addSong(self, s):
        self.songList.append(s)

    def play(self):
        if self.isLoop:
            while self.isLoop:
                for s in self.songList:
                    print(f'Title : {s.title}, Singer : {s.singer}, Play Time : {s.playTime}sec')
                    sleep(s.playTime)
        else:
            for s in self.songList:
                print(f'Title : {s.title}, Singer : {s.singer}, Play Time : {s.playTime}sec')
                sleep(s.playTime)

    def suffle(self):
        random.shuffle(self.songList)

    def setIsLoop(self, flag):
        self.isLoop = flag


