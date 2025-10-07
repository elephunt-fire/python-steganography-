from tkinter import *
from tkinter import filedialog
import tkinter as tk
from PIL import Image , ImageTk
from stegano import lsb
import os

root =Tk()
root.title('Steganography - Hiding a text in an Image')
root.geometry('700x500+150+180')
root.resizable(False,False)
root.configure(bg = '#2f4155')

def openImage():
    global filename
    filename = filedialog.askopenfilename(initialdir=os.getcwd(),
                                          title='Select Image File' ,
                                          filetypes = (('Png file', '*.png'),
                                                      ('Jpg File' , '*.jpg'),
                                                      ('All file', '*.txt')))
    if filename:
        img = Image.open(filename)
        img = img.resize((310, 270), Image.Resampling.LANCZOS)
        img = ImageTk.PhotoImage(img)
        label.configure(image=img, width=310, height=270)
        label.image = img
def hideImage() :
    global secret
    message = text1.get(1.0  ,END)
    secret = lsb.hide(str(filename) , message)
def showImage() :
    try:
        clear_message = lsb.reveal(filename)
        text1.delete(1.0, END)
        text1.insert(END, clear_message)
    except IndexError:
        text1.delete(1.0, END)
        text1.insert(END, "No hidden message found in this image.")
    except Exception as e:
        text1.delete(1.0, END)
        text1.insert(END, f"An error occurred: {str(e)}")
def saveImage() :
    file_extension = os.path.splitext(filename)[1]  # This will give you '.jpg' or '.png'

    # Save the secret image with the same extension as the original
    save_filename = f"hidden{file_extension}"
    secret.save(save_filename)


# icon
image_icon = PhotoImage(file = 'logo.jpg')
root.iconphoto(False, image_icon)

# logo
image_logo  = PhotoImage(file='logo.png')
Label(root, image = image_logo , bg ='#2f4155').place(x=10 , y= 10)

Label(root,text='Cyber Security Expert' , bg = '#2d4155' , fg ='white' , font ='arial 25 bold ').place(x=100, y = 20)

#First Frame -> Viewing the image
f =Frame(root,bd = 3 , bg = 'black' , width=340 , height=280 , relief=GROOVE)
f.place(x=10, y=80)

label = Label(f, bg = 'black')
label.place(x=40 , y= 10)

# Secound Frame
frame2  = Frame(root , bd= 3 , bg= 'white' , width=340 , height=280 , relief=GROOVE)
frame2.place(x=350 , y= 80)

# Secound Frame -> Text Box
text1 = Text(frame2, font='Robote 20', bg= 'white' , fg = 'black' , relief=GROOVE , wrap= WORD)
text1.place(x=0 , y=0 , width = 320 , height = 295)
scrollbar1 = Scrollbar(frame2)
scrollbar1.place(x=320 , y = 0 , height= 300)
scrollbar1.configure(command=text1.yview)
text1.configure(yscrollcommand=scrollbar1.set)

#Third Frame
frame3 = Frame(root , bd = 3 , bg ='#2f4155' , width=330 , height=100 ,relief= GROOVE)
frame3.place(x=10 , y =370)

Button(frame3, text = 'Open Image' , width=10 , height= 2 , font = 'arial 14 bold', command=openImage).place(x=20 ,y= 30)
Button(frame3, text = ' Save Image' , width=10 , height= 2 , font = 'arial 14 bold' , command=saveImage).place(x=180 ,y= 30)
Label(frame3, text='Picture , Image, Photo File' , bg = '#2f4155' , fg= 'yellow').place(x= 20 , y = 5)

#Fourth Frame
frame4 = Frame(root , bd = 3 , bg ='#2f4155' , width=330 , height=100 ,relief= GROOVE)
frame4.place(x=360 , y =370)

Button(frame4, text = 'Hide Data' , width=10 , height= 2 , font = 'arial 14 bold' , command=hideImage).place(x=20 ,y= 30)
Button(frame4, text = ' Show Data' , width=10 , height= 2 , font = 'arial 14 bold' , command=showImage).place(x=180 ,y= 30)
Label(frame4, text='Picture , Image, Photo File' , bg = '#2f4155' , fg= 'yellow').place(x= 20 , y = 5)

root.mainloop()
