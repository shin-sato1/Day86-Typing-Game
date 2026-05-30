from tkinter import *
import math
import random

#create window widget
window = Tk()
window.config(background='black')
window.title('Typing Game')
window.geometry('500x500')


def timer(count):
    global typing_text
    #countが秒数で入ってくる。その秒数が60をいくつ持っているか確認している
    game_time_min = math.floor(count / 60)
    #60で割り切れないものが秒数になる。185s = 60 * 3 + 5　この5が5sということ。 
    game_time_sec = count % 60

    #もし1s~9sだったら、0をつけて00表記になるようにする。
    if game_time_sec < 10:
        game_time_sec = f'0{game_time_sec}'

    label_timer.config(text=f'{game_time_min}:{game_time_sec}')

    if count > 0:
        window.after(1000,timer,count-1)
    else:
        label_timer.config(text='Finish',bg='red')
        text.config(state='normal')
        text.delete('1.0',END)
        window.unbind('<Key>')
        result()

# timerを一番上に表示する 00:00形式で
min_time = 1
game_time = min_time * 60
label_timer = Label(window)
label_timer.pack()
timer(game_time)


#display prompt text on window
typing_texts = [
    'The quick brown fox jumps over the lazy dog while students practice typing faster every single day.',
    
    'Programming becomes easier with practice when you write code carefully and learn from small mistakes every day.',

]

text = Text(window, font=('Arial', 20),width=40, height=10)
text.pack()
text.tag_config('green',foreground='green')
text.tag_config('red',foreground='red')

def display_question():
    global typing_texts
    global typing_text
    #typing_textsから問題をランダムに選ぶ
    typing_text = random.choice(typing_texts)

    text.insert('1.0',typing_text)
    text.config(state='disabled')

    #一度選んだ問題は消して、同じ問題が出ないようにする
    typing_texts.remove(typing_text)

display_question()

#receve word from user input
def user_input(event):
    confirm_input(event.char)

window.bind('<Key>',user_input)

def renew_display():
    global count_user_input
    global typing_text

    count_user_input = 0
    count_question_input = 0
    
    print('hello')
    text.config(state='normal')
    text.delete('1.0',END)
    typing_text = ''

    if not typing_texts:
        print('empty')
        window.unbind('<Key>')

        result()
        return

    display_question()


#If user input and prompt match then text color change
count_user_input = 0
total_miss_input = 0
total_correct_input = 0
game_finished = False

def confirm_input(user_word):
    global count_user_input
    global typing_text
    global total_correct_input
    global total_miss_input

    if not user_word.isalpha() and user_word != ' ' and user_word != '.':
        print('無効文字')
        return
    
    if count_user_input >= len(typing_text):
        return

    if user_word == typing_text[count_user_input]:
        text.tag_remove('red',f'1.{count_user_input}',f'1.{count_user_input+1}')

        text.tag_add('green',f'1.{count_user_input}',f'1.{count_user_input+1}')
        count_user_input += 1
        total_correct_input += 1
    else:
        text.tag_add('red',f'1.{count_user_input}',f'1.{count_user_input+1}')
        total_miss_input += 1
    
    #user_inputが問題の文字数を超えたら、user_inputをクリア、textを更新できるようにする、
    #このif文を count_user_input += 1する処理の前におくと、次呼び出された時にしか検知しないので後におく
    if len(typing_text) <= count_user_input:

        print(total_correct_input)
        print(total_miss_input)

        renew_display()

def result():
    global game_finished
    if game_finished:
        return
    game_finished = True

    text.config(state='normal')
    text.insert('1.0','Result\n')
    text.insert('2.0',f'Total Correct Typing: {total_correct_input}\n')
    text.insert('3.0',f'Total Miss Typing: {total_miss_input}')
    text.config(state='disabled')
    

window.mainloop()