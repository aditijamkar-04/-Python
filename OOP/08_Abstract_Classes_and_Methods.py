
# Abstraction


from abc import ABC, abstractmethod


# 1. Abstract Class and Abstract Method

class Payment(ABC):

    @abstractmethod
    def transaction(self):
        pass


class Credit_Card(Payment):

    # Must implement the abstract method.
    def transaction(self):
        print("Payment done by credit card")

    def payment_status(self):
        print("done")


obj = Credit_Card()

obj.transaction()
obj.payment_status()


# 2. Abstract Class with Multiple Abstract Methods

class Spotify(ABC):

    @abstractmethod
    def playing(self):
        print("play me")

    @abstractmethod
    def pause(self):
        pass

    @abstractmethod
    def next(self):
        pass


class Song(Spotify):

    def playing(self):
        print("playing aam jahe munde")

    def pause(self):
        print("pause the song")

    def next(self):
        print("play next chambal ke daku")


class Video(Spotify):

    def playing(self):
        print("playing video")

    def pause(self):
        print("pause video")

    def next(self):
        print("play next video")


class Podcast(Spotify):

    def playing(self):
        print("playing podcast")

    def pause(self):
        print("pause podcast")

    def next(self):
        print("play next podcast")


# Usage

obj = Podcast()

obj.playing()
obj.pause()
obj.next()

obj = Song()

obj.playing()
obj.pause()
obj.next()

obj = Video()

obj.playing()
obj.pause()
obj.next()


# Abstract class cannot be instantiated directly.

# INVALID:
# s = Spotify()
