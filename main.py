from tkinter import *

#create window widget
window = Tk()
window.config(background='black')
window.title('Typing Game')
window.geometry('500x500')

#display prompt text on window
text_item = []
typing_text = 'The quick brown fox jumps over the lazy dog while students practice typing faster every single day.'
text = Text(window, font=('Arial', 20),width=40, height=10)
text.pack()

for item in typing_text:
    text_item.append(item)
text.insert('1.0',"".join(text_item))
text.config(state='disabled')

#receve word from user input
def user_input(event):
    #下ののやり方だとentry内にある文字を全て受け取る。thという文字を認識するようになる
    # user_string = user_entry.get()

    #confirm word
    # print(f'user_input functionで受け取った{event.char}です')
    confirm_input(event.char)

user_entry = Entry()
user_entry.pack()
user_entry.bind('<KeyRelease>',user_input)


#If user input and prompt match then text color change
num = 0
def confirm_input(user_word):
    global num
    if user_word == text_item[num]:
        text.tag_add('green',f'1.{num}',f'1.{num+1}')
        text.tag_config('green',foreground='green')
        num += 1
    else:
        text.tag_add('red',f'1.{num}',f'1.{num+1}')
        text.tag_config('red',foreground='red')










#labelでは特定の文字を変更できないということなので使わない
# lable = Label(text=" ".join(text_item),wraplength=500,justify='left',fg='green')
# lable.pack()


# text_box = Text(window)
# text_box.insert(END,typing_text)
# text_box.pack()






window.mainloop()