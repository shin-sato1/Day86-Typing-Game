from tkinter import *
window = Tk()
window.config(background='black')
window.title('Typing Game')
window.geometry('500x500')


typing_text = 'A curious programmer opened a small laptop in a quiet café near the station ' \
'and decided to practice typing for one full hour without checking social media or watching videos. ' \
'At first, the fingers moved slowly and many mistakes appeared on the screen, ' \
'but after repeating the same exercise again and again, the rhythm of the keyboard ' \
'became smoother and more comfortable. Outside the window, the evening rain continued to ' \
'fall softly while warm coffee filled the air with a relaxing smell. The programmer noticed ' \
'that accurate typing was not only about speed but also about staying calm, focusing ' \
'on each sentence, and building steady habits every day. By the end of the practice session, ' \
'long paragraphs that once felt difficult could now be typed with confidence and much less hesitation.'


text_box = Text(window)
text_box.insert(END,typing_text)
text_box.pack()






window.mainloop()