from PyQt5.QtCore import Qt 
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout,QHBoxLayout,QRadioButton,QGroupBox,QButtonGroup
from random import *
def resoult():
    ansgroop.show()
    radiogroop.hide()
    buton.setText('Cледующий вопрос')
def ok():
    if buton.text()=='Ответить':
        check_ans()
    else:
        next_question()
        showquestion()
def showquestion():
    ansgroop.hide()
    radiogroop.show()
    buton.setText('Ответить')
    radioGroop.setExclusive(False)
    k1.setChecked(False)
    k2.setChecked(False)
    k3.setChecked(False)
    k4.setChecked(False)
    radioGroop.setExclusive(True)
def ask(q):
    
    shuffle(answers)
    answers[0].setText(q.rans)
    answers[1].setText(q.wrng1)
    answers[2].setText(q.wrng2)
    answers[3].setText(q.wrng3)
    q1.setText(q.question)
    otvet.setText(q.rans)
    showquestion()
def next_question():
    main_win.now_question+=1
    if main_win.now_question>=len(questions_list):
        main_win.now_question=0
    q=questions_list[main_win.now_question]
    ask(q)
def check_ans():
    if answers[0].isChecked():
        corect('pravilno')
    else:
        if answers[1].isChecked() or answers[2].isChecked() or answers[3].isChecked():
            corect('nepravilno')
def corect(res):
    horosho.setText(res)
    resoult()
class Question():
    def __init__(self,question,rans,wrng1,wrng2,wrng3):
        self.question = question
        self.rans=rans
        self.wrng1=wrng1
        self.wrng2=wrng2
        self.wrng3=wrng3
questions_list = []
questions_list.append(Question('(x+5):2=5','x=5','x=4','x=1','x=7'))
questions_list.append(Question('3 в 6 степени','729','670','18','527'))
questions_list.append(Question('43:2','21,5','19,9999...','25','67,67'))
app = QApplication([])
main_win = QWidget()
main_win.setWindowTitle('Memory Card')
main_win.resize(800,400)
v_line =QVBoxLayout()
q1=QLabel('vopros')
k1=QRadioButton()
k2=QRadioButton()
k3=QRadioButton()
k4=QRadioButton()
answers=[k1,k2,k3,k4]
radioGroop=QButtonGroup()
radioGroop.addButton(k1)
radioGroop.addButton(k2)
radioGroop.addButton(k3)
radioGroop.addButton(k4)
radiogroop=QGroupBox('variant atvetav')
h1=QHBoxLayout()
h2=QHBoxLayout()
v1=QVBoxLayout()
h1.addWidget(k1)
h1.addWidget(k2)
h2.addWidget(k3)
h2.addWidget(k4)
v1.addLayout(h1)
v1.addLayout(h2)
radiogroop.setLayout(v1)
v2=QVBoxLayout()
ansgroop=QGroupBox('2')
horosho=QLabel('prav-neprav?')
otvet=QLabel('otvet')
v2.addWidget(horosho)
v2.addWidget(otvet)
ansgroop.setLayout(v2)
buton=QPushButton('Ответить')
v_line.addWidget(q1,alignment=Qt.AlignCenter)
v_line.addWidget(radiogroop,alignment=Qt.AlignCenter)
v_line.addWidget(ansgroop,alignment=Qt.AlignCenter)
v_line.addWidget(buton,alignment=Qt.AlignCenter)
main_win.setLayout(v_line)
buton.clicked.connect(ok)
ansgroop.hide()
main_win.now_question= -1
next_question()
main_win.show()
app.exec_()
