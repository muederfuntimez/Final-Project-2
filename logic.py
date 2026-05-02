from PyQt6.QtWidgets import *
from Title import *
from Game import *
from GameOver import *
import random




class TitleLogic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        """
        Initializes the title window
        """

        super().__init__()
        self.setupUi(self)
        self.startButton.clicked.connect(self.game_screen)



    def game_screen(self):
        """
        Switches to the game screen, also resets stats of the game
        """

        self.game_window = GameLogic()
        self.game_window.show()
        self.close()



class GameLogic(QMainWindow, Ui_Game):
    def __init__(self):
        """
        Sets up the game window, the word back, what the current word is,
        the lives, and resets the score to 0
        """

        super().__init__()
        self.setupUi(self)

        self.word_bank = ["shout", "gamer", "piggy", "final", "sonic", "logic", "ramen", "torch", "spicy", "punch"
                     "swear", "lunch", "drink", "stink", "shoes", "manor", "flesh", "words", "teach", "fruit"
                     "boost", "boots", "tools", "snake", "glove", "lover", "clown", "pound", "sound", "black",
                     "white", "paper", "essay", "smell", "light", "sight", "right", "train", "brain", "shame"
                     "false", "shout", "album", "chart", "smart", "trash", "brash", "slash", "sword", "clock"]

        self.word_up = self.word_bank[random.randint(0, 50)]

        self.lives = 6

        self.score = 0



        self.submit_button.clicked.connect(self.answer)



    def answer(self):
        """
        Processes the input from the user, firstly it tries to see if the input is valid,
        if the input is more than one character, it will force a valueError, which will
        prompt the user to reenter their input in hopes of a letter.


        :return:
        """

        try:
            if len(str(self.letter_input.toPlainText())) != 1:
                raise ValueError
            else:
                """
                Once the function makes it pass the verification process, it then sees if the letter is in the word,
                if it is, it will slot itself within the current word at the top left, and once it is complete,
                the player is rewarded with one score, try to get 3!
                
                """
                if str(self.letter_input.toPlainText()) in self.word_up:
                    for i in range(0,5):
                        if self.word_up[i] == self.letter_input.toPlainText():

                            self.current_word.setText(self.current_word.text()[:i] + self.letter_input.toPlainText() + self.current_word.text()[i+1:])

                            self.letter_input.setPlaceholderText("Correct letter guessed!")
                    self.letter_input.setText("")

                    if "_" not in self.current_word.text():
                        self.score += 1
                        self.letter_input.setPlaceholderText(f"Score: {self.score}")
                        self.current_word.setText("_____")
                        self.word_up = self.word_bank[random.randint(0, 50)]

                else:
                    """
                    If the letter is not in the word, the stick man will have one body part hung and the player will lose
                    a life. If all parts of the stick man are hung, it will switch over to the game over screen
                    
                    """
                    self.letter_input.setText("")
                    self.lives -= 1
                    self.lives_label.setText("Lives: " + str(self.lives))
                    if not self.stickman_head.isEnabled():
                        self.stickman_head.setEnabled(True)
                    elif not self.stickman_body.isEnabled():
                        self.stickman_body.setEnabled(True)
                    elif not self.stickman_arm1.isEnabled():
                        self.stickman_arm1.setEnabled(True)
                    elif not self.stickman_arm2.isEnabled():
                        self.stickman_arm2.setEnabled(True)
                    elif not self.stickman_leg1.isEnabled():
                        self.stickman_leg1.setEnabled(True)
                    else:
                        self.stickman_leg2.setEnabled(True)
                        self.game_over()


        except ValueError:
            self.letter_input.setText("")
            self.letter_input.setPlaceholderText("Please enter a single letter")




    def game_over(self):
        """
        This is the code that switches to the game over screen
        """
        self.game_window = GameOverLogic()
        self.game_window.show()
        self.close()

class GameOverLogic(QMainWindow, Ui_HangmanGameOver):
    def __init__(self):
        """
        Code to Set up the game over screen
        """
        super().__init__()
        self.setupUi(self)

        self.pushButton.clicked.connect(self.main_menu)

    def main_menu(self):
        """
        Takes the player back to the title screen from the game over screen once
        they hit the prompted button
        """
        self.game_window = TitleLogic()
        self.game_window.show()
        self.close()




