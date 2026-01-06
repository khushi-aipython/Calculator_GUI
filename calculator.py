from tkinter import *
root=Tk()
first_num=second_num=operator=None
#---------function to show digit on result_label--------
def show_result (digit):
    current=result_label['text']
    new=current+str(digit)
    result_label.config(text=new)
#--------function to clear digits on result_label----------
def clear():
    result_label.config(text='')
#---------opertors_control-----
def operators_control(op):
    global first_num,operator
    if result_label['text'] == '':
        return 
    first_num=int(result_label['text'])
    operator=op
    result_label.config(text="")
#-------get result-----------
def get_result():
    global first_num,second_num,operator
    
    second_num=int(result_label['text'])

    if operator =='+':
        result_label.config(text=str(first_num + second_num))
    elif operator=='-':
        result_label.config(text=str(first_num - second_num))
    elif operator =='*':
        result_label.config(text=str(first_num * second_num))
    else:
        if second_num == 0:
           result_label.config(text='Error')
        else:
            result_label.config(text=str(round(first_num / second_num,2)))
#--------Get input from keyboard--------
def key_press(event):
    if event.char.isdigit():
        show_result(event.char)
    elif event.char in '+/*-':
        operators_control(event.char)
    elif event.char =='\r' or event.char=='=':
        get_result()
    elif event.char.lower()=='c':
        clear()
root.bind('<Key>',key_press)

#-------basic styling---------
root.geometry('280x340')
root.resizable(0,0)
root.configure(background='black')
root.title('Standard Calculator')
root.iconbitmap('calculator.ico')
#--------process and result viwer-----------
result_label=Label(root,text='',fg='white',background='black')
result_label.grid(row=0,column=0,columnspan=5,pady=20,sticky='w')
result_label.config(font=('verdena',30))
#---------buttons------------
def create_button(text,row,col,command):
    btn=Button(text=text,fg='#8f6d6d',background='black',width=5,height=2,command=command)
    btn.grid(row=row, column=col)
    btn.config(font=('Verdana',14))
    return btn

create_button('7',1,0,lambda:show_result(7))
create_button('8',1,1,lambda:show_result(8))
create_button('9',1,2,lambda:show_result(9))
create_button('+',1,3,lambda:operators_control('+'))
create_button('4',2,0,lambda:show_result(4))
create_button('5',2,1,lambda:show_result(5))
create_button('6',2,2,lambda:show_result(6))
create_button('-',2,3,lambda:operators_control('-'))
create_button('1',3,0,lambda:show_result(1))
create_button('2',3,1,lambda:show_result(2))
create_button('3',3,2,lambda:show_result(3))
create_button('*',3,3,lambda:operators_control('*'))
create_button('0',4,0,lambda:show_result(0))
create_button('C',4,1,lambda:clear())
create_button('=',4,2,lambda:get_result())
create_button('/',4,3,lambda:operators_control('/'))
root.mainloop()