from tkinter import *
import random

class TypingGame:
    def __init__(self):
        #create window widget
        self.window = Tk()
        self.window.config(background='black')
        self.window.title('Typing Game')
        self.window.geometry('500x500')
        self.label_timer = Label(self.window)
        self.text = Text(self.window, font=('Arial', 20),width=40, height=10)
        self.typing_texts = [
            'The quick brown fox jumps over the lazy dog while students practice typing faster every single day.',
    
            'Programming becomes easier with practice when you write code carefully and learn from small mistakes every day.',
        ]
        self.typing_text = ''
        #If user input and prompt match then text color change
        self.count_user_input = 0
        self.total_correct_input = 0
        self.total_miss_input = 0

        self.game_finished = False
        self.label_timer.pack()
        self.text.pack()
        self.text.tag_config('green',foreground='green')
        self.text.tag_config('red',foreground='red')
        self.window.bind('<Key>',self.user_input)
    
    def timer(self,count):
        #countが秒数で入ってくる。その秒数が60をいくつ持っているか確認している
        game_time_min = count // 60
        #60で割り切れないものが秒数になる。185s = 60 * 3 + 5　この5が5sということ。 
        game_time_sec = count % 60

        #もし1s~9sだったら、0をつけて00表記になるようにする。
        if game_time_sec < 10:
            game_time_sec = f'0{game_time_sec}'

        self.label_timer.config(text=f'{game_time_min}:{game_time_sec}')

        if count > 0:
            self.window.after(1000,self.timer,count-1)
        else:
            self.label_timer.config(text='Finish',bg='red')
            self.text.config(state='normal')
            self.text.delete('1.0',END)
            self.window.unbind('<Key>')
            self.result()

    #display prompt text on window
    def display_question(self):
        self.text.config(state='normal')
        self.text.delete('1.0',END)
        #typing_textsから問題をランダムに選ぶ
        self.typing_text = random.choice(self.typing_texts)

        self.text.insert('1.0',self.typing_text)
        self.text.config(state='disabled')

        #一度選んだ問題は消して、同じ問題が出ないようにする
        self.typing_texts.remove(self.typing_text)

    #receve word from user input
    def user_input(self,event):
        self.confirm_input(event.char)

    
    def renew_display(self):
        self.count_user_input = 0
        print('hello')
        self.text.config(state='normal')
        self.text.delete('1.0',END)

        if not self.typing_texts:
            print('empty')
            self.window.unbind('<Key>')
            self.result()
            return

        self.display_question()


    def confirm_input(self,user_word):
        if not user_word.isalpha() and user_word != ' ' and user_word != '.':
            print('無効文字')
            return
        
        if self.count_user_input >= len(self.typing_text):
            return

        if user_word == self.typing_text[self.count_user_input]:
            self.text.tag_remove('red',f'1.{self.count_user_input}',f'1.{self.count_user_input+1}')

            self.text.tag_add('green',f'1.{self.count_user_input}',f'1.{self.count_user_input+1}')
            self.count_user_input += 1
            self.total_correct_input += 1
        else:
            self.text.tag_add('red',f'1.{self.count_user_input}',f'1.{self.count_user_input+1}')
            self.total_miss_input += 1
        
        #user_inputが問題の文字数を超えたら、user_inputをクリア、textを更新できるようにする、
        #このif文を count_user_input += 1する処理の前におくと、次呼び出された時にしか検知しないので後におく
        if len(self.typing_text) <= self.count_user_input:
            print(self.total_correct_input)
            print(self.total_miss_input)
            self.renew_display()
    
    def result(self):
        if self.game_finished:
            return
        self.game_finished = True

        self.text.config(state='normal')
        self.text.delete('1.0',END)

        self.text.insert('1.0','Result\n')
        self.text.insert('2.0',f'Total Correct Typing: {self.total_correct_input}\n')
        self.text.insert('3.0',f'Total Miss Typing: {self.total_miss_input}')
        self.text.config(state='disabled')



game = TypingGame()
# timerを一番上に表示する 00:00形式で
min_time = 1
game_time = min_time * 60
game.display_question()
game.timer(game_time)
game.window.mainloop()