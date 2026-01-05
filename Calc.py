import sys
from PyQt5.QtWidgets import QApplication,QWidget,QLineEdit,QPushButton,QVBoxLayout,QGridLayout

#create Application
app=QApplication(sys.argv)

#Create Window
window=QWidget()
window.setWindowTitle("Calculator")
window.setFixedSize(300,400)

#Display
display=QLineEdit()
display.setReadOnly(True)
display.setFixedHeight(50)
display.setStyleSheet("font-size:24px")

#Functions
def add_to_display(text):
    display.setText(display.text()+text)

def clear_display():
    display.setText("")

def calculate():
    try:
        result=str(eval(display.text()))
        display.setText(result)
    except:
        display.setText("Error")

#Buttons
buttons=[
['7','8','9','/'],
['4','5','6','*'],
['1','2','3','-'],
['0','C','=','+'],
]

#Layout
grid=QGridLayout()

for row in range (4):
    for col in range(4):
        btn_txt=buttons[row][col]
        button=QPushButton(btn_txt)
        button.setFixedSize(60,60)
        button.setStyleSheet("font-size:18px")

        if btn_txt=="C":
            button.clicked.connect(clear_display)
            grid.addWidget(button,row,col)
        elif btn_txt=="=":
            button.clicked.connect(calculate)
            grid.addWidget(button,row,col)
        else:
            button.clicked.connect(lambda clicked,text=btn_txt:add_to_display(text))
            grid.addWidget(button,row,col)

main_layout=QVBoxLayout()
main_layout.addWidget(display)
main_layout.addLayout(grid)

window.setLayout(main_layout)
window.show()

sys.exit(app.exec())
