__project__: "geometry by console."
__description__: "physics class"
__author__: "Héctor Rodríguez"
__email__: "coderhector@gmail.com"
__version__: "0.0.1"
__date__: "2017/09/08"
__software__: "Python"
__site__: "Hecho en México"


import sys
from tkinter import *
from tkinter import messagebox
from math import *

#  Graphic header by console:
if True:
    str = "\`i;.^"
    for i in str:
        print(chr(len(str))*80)
        char = chr(len(str))
        break
    #print("*"*80)
    print("*"*1," "*22,"* * * G E O M E T R Y * * *"," "*25,"*"*1)
    print("*"*1," "*28,"Rectangle"," "*37,"*"*1)
    print("*"*1," "*28,"Triangle-Rectangle"," "*28,"*"*1)
    print("*"*1," "*28,"Cube"," "*42,"*"*1)
    print(chr(2)*80)


#  M a i n    c o n s t r u c t o r :
class Geometry():
    def __init__(self,width,height,deep):
        self.w = width
        self.h = height
        self.d = deep

class Rectangle(Geometry):

    def perimeter_rec(self):
        """
        >>> width = 3
        >>> height = 4
        perimeter Rectangle = 14.00
        """
        if self.w == 0 or self.h == 0:
            per_rec = 0
        else:
            per_rec = self.w*2 + self.h*2
        return per_rec

    def area_rec(self):
        """
        >>> width = 3
        >>> height = 4
        area Rectangle= 12.00
        """
        return self.w * self.h

class Triangle(Geometry):

    def perimeter_tri(self):
        """
        >>> width = 3
        >>> height = 4
        perimeter Triangle = 12.00
        """
        if self.w == 0 or self.h == 0:
            per_tri = 0
        else:
            c = sqrt((self.w**2) + (self.h**2)) # hipotenusa
            per_tri = self.w + self.h + c
        return per_tri

    def area_tri(self):
        """
        >>> width = 3
        >>> height = 4
        area Triangle = 6.00
        """
        return (self.w * self.h) / 2

class Cube(Geometry):

    def volume_cube(self):
        """
        >>> width = 3
        >>> height = 4
        >>> deep = 5
        volume Cube = 60.00
        """
        return self.w * self.h * self.d

#  G r a p h i c    I n t e r f a c e :
def interface(root):

    #  R e q u e s t :
    def request():

        # Main list:
        lista = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ*/,;:.+-#$%&""''=?")
        lista_2 = list("0123456789.")
        lista_3 = [0,1,2,3,4,5,6,7,8,9]

        # Initialice empty list:
        dim = []

        # D a t a    b y    s c r e e n :
        try:
            print("\n>>> M E A S U R E :")

            #  w i d t h :
            width = number1.get()
            dim.append([L for W in width for L in lista if W == L])
            width = float(number1.get())
            print("width = ",width)

            #  h e i g h t :
            height = number2.get()
            dim.append([L for H in height for L in lista if H == L])
            height = float(number2.get())
            print("height = ",height)

            #  d e e p :
            deep = number3.get()
            dim.append([L for D in deep for L in lista if D == L])

            #for cero in deep:
                #for ce in lista_2:
                    #if cero == ce:
                        #print("Get deep Up",chr(24))
            deep = float(number3.get())
            print("deep = ",deep)



        # L a b e l    R E S U L T    E R R O R :
        except ValueError:
            #print("DIM",dim)
            #print(type(dim))
            rec_per = Label(root,text=("Error",dim), width=17, font=font)
            rec_per.grid(row=4, column=2, padx=1,pady=1)
            rec_per.config(bg="#dfdfdf", fg="red")

            rec_area = Label(root,text=("Error",dim), width=17, font=font)
            rec_area.grid(row=5, column=2, padx=1,pady=1)
            rec_area.config(bg="#dfdfdf", fg="red")

            tri_per = Label(root,text=("Error",dim), width=17, font=font)
            tri_per.grid(row=4, column=3, padx=1,pady=1)
            tri_per.config(bg="#dfdfdf", fg="red")

            tri_area = Label(root,text=("Error",dim), width=17, font=font)
            tri_area.grid(row=5, column=3, padx=1,pady=1)
            tri_area.config(bg="#dfdfdf", fg="red")

            vol_cube = Label(root,text=("Error",dim), width=17, font=font)
            vol_cube.grid(row=6, column=4, padx=1,pady=1)
            vol_cube.config(bg="#dfdfdf", fg="red")

            print(">>> No ceros, No string!\n>>> Get numbers, please...\n")

            messagebox.showinfo("Not data valid", message="No ceros, No string!\nGet numbers, please...")
            #print("Getting out...")
            #sys.exit()


        # Call methods:
        my_rectangle = Rectangle(width,height,deep)
        p_r = my_rectangle.perimeter_rec()
        a_r = my_rectangle.area_rec()

        my_triangle = Triangle(width,height,deep)
        p_t = my_triangle.perimeter_tri()
        a_t = my_triangle.area_tri()

        my_cube = Cube(width,height,deep)
        v_c = my_cube.volume_cube()

        # Graphic result by console:
        if True:
            print("*"*80)
            print(" "*14,"RECTANGLE"," "*6,"TRIANGLE-RECTANGLE"," "*6,"CUBE"," "*6,"UNIT")
            print ("perimeter :"," "*6,"%0.2f" %p_r," "*14,"%0.2f" %p_t," "*14,"X"," "*8,"mt.")
            print ("     area :"," "*7,"%0.2f" %a_r," "*14,"%0.2f" %a_t," "*14,"X"," "*8,"mt2.")
            print ("   volume :"," "*8,"X"," "*18,"X"," "*13,"%0.2f" %v_c," "*6,"mt3.")
            print("*"*80)
            print()

        # L a b e l    R E S U L T    N O R M A L :
        if True:
            rec_per = Label(root,text=("%0.2f" % p_r), font=font)
            rec_per.grid(row=4, column=2, padx=1,pady=1)
            rec_per.config(bg="#dfdfdf", fg="#020134")

            rec_area = Label(root,text=("%0.2f" % a_r), font=font)
            rec_area.grid(row=5, column=2, padx=1,pady=1)
            rec_area.config(bg="#dfdfdf", fg="#020134")

            tri_per = Label(root,text=("%0.2f" % p_t), font=font)
            tri_per.grid(row=4, column=3, padx=1,pady=1)
            tri_per.config(bg="#dfdfdf", fg="#020134")

            tri_area = Label(root,text=("%0.2f" % a_t), font=font)
            tri_area.grid(row=5, column=3, padx=1,pady=1)
            tri_area.config(bg="#dfdfdf", fg="#020134")

            vol_cube = Label(root,text=("%0.2f" % v_c), font=font)
            vol_cube.grid(row=6, column=4, padx=1,pady=1)
            vol_cube.config(bg="#dfdfdf", fg="#020134")


    #  C l e a r :
    def mclear():
        entry_1.delete(0,END)
        entry_2.delete(0,END)
        entry_3.delete(0,END)

    #  L a b e l,  E n t r y,  B u t t o n :
    if True:
        #    Label Bases Geometrics measure:
        #LBMG_BASE = Label(root, text=" ", width=17)
        #LBMG_BASE.grid(row=1, column=1, padx=1, pady=1)
        #LBMG_BASE.config(bg="#dfdfdf")

        #LBMG_HEIGHT = Label(root, text=" ", width=17)
        #LBMG_HEIGHT.grid(row=2, column=1, padx=1, pady=1)
        #LBMG_HEIGHT.config(bg="#dfdfdf")

        #LBMG_MED_EXT = Label(root, text=" ", width=17)
        #LBMG_MED_EXT.grid(row=3, column=1, padx=1, pady=1)
        #LBMG_MED_EXT.config(bg="#dfdfdf")

        #    Label Bases Rectangle:
        #LBR_PER = Label(root, text=" ", width=17)
        #LBR_PER.grid(row=4, column=2, padx=1, pady=1)
        #LBR_PER.config(bg="#dfdfdf")

        #LBR_AREA = Label(root, text=" ", width=17)
        #LBR_AREA.grid(row=5, column=2, padx=1, pady=1)
        #LBR_AREA.config(bg="#dfdfdf")

        #    Label Bases Triangle:
        #LBT_PER = Label(root, text=" ", width=17)
        #LBT_PER.grid(row=4, column=3, padx=1, pady=1)
        #LBT_PER.config(bg="#dfdfdf")

        #LBT_AREA = Label(root, text=" ", width=17)
        #LBT_AREA.grid(row=5, column=3, padx=1, pady=1)
        #LBT_AREA.config(bg="#dfdfdf")

        #    Label Bases Cube:
        #LBC_VOL = Label(root, text=" ", width=17)
        #LBC_VOL.grid(row=6, column=4, padx=1, pady=1)
        #LBC_VOL.config(bg="#dfdfdf")

        #    E n t r y :
        entry_1 = Entry(root, textvariable=number1, width=20, font=font)
        entry_1.grid(row=1, column=1, padx=1,pady=0)
        entry_1.config(bg="#dfdfdf", fg="#020134", justify="center")

        entry_2 = Entry(root, textvariable=number2, width=20, font=font)
        entry_2.grid(row=2, column=1, padx=1,pady=0)
        entry_2.config(bg="#dfdfdf", fg="#020134", justify="center")

        entry_3 = Entry(root, textvariable=number3, width=20, font=font)
        entry_3.grid(row=3, column=1, padx=1,pady=0)
        entry_3.config(bg="#dfdfdf", fg="#020134", justify="center")

        #    L a b e l    H E A D E R :
        clase = Label(root, text="SORT", width=17, font=font)
        clase.grid(row=0, column=0, padx=1, pady=1)
        clase.config(bg="#020134", fg="white")

        measure = Label(root, text="MEASURE", width=17, font=font)
        measure.grid(row=0, column=1, padx=1, pady=1)
        measure.config(bg="#020134", fg="white")

        rectangle = Label(root, text="RECTANGLE", width=17, font=font)
        rectangle.grid(row=0, column=2, padx=1, pady=1)
        rectangle.config(bg="#020134", fg="white")

        triangle = Label(root, text="TRIANGLE", width=17, font=font)
        triangle.grid(row=0, column=3, padx=1, pady=1)
        triangle.config(bg="#020134", fg="white")

        cube = Label(root, text="CUBE", width=17, font=font)
        cube.grid(row=0, column=4, padx=1, pady=1)
        cube.config(bg="#020134", fg="white")

        #    L a b e l    S O R T :
        width = Label(root, text="WIDTH", width=17, font=font)
        width.grid(row=1, column=0, padx=1, pady=1)
        width.config(bg="#dfdfdf")

        height = Label(root, text="HEIGHT", width=17, font=font)
        height.grid(row=2, column=0, padx=1, pady=1)
        height.config(bg="#dfdfdf")

        deep = Label(root, text="DEEP", width=17, font=font)
        deep.grid(row=3, column=0, padx=1, pady=1)
        deep.config(bg="#dfdfdf")

        peerimeter = Label(root, text="PERIMETER", width=17, font=font)
        peerimeter.grid(row=4, column=0, padx=1, pady=1)
        peerimeter.config(bg="#dfdfdf")

        area = Label(root, text="AREA", width=17, font=font)
        area.grid(row=5, column=0, padx=1, pady=1)
        area.config(bg="#dfdfdf")

        volume = Label(root, text="VOLUME", width=17, font=font)
        volume.grid(row=6, column=0, padx=1, pady=1)
        volume.config(bg="#dfdfdf")


        #    B u t t o n :
        calculate = Button(root, text="CALCULATE", width=17, font=font, command=request)
        calculate.grid(row=7, column=0, padx=1,pady=1)
        calculate.config(bg="#dbc000", fg="#020134")

        clear = Button(root, text="CLEAR", width=17, font=font, command=mclear)
        clear.grid(row=8, column=0, padx=1,pady=1)
        clear.config(bg="#004408", fg="#d3d4d4")

        exit = Button(root, text="EXIT", width=17, font=font, command=root.destroy)
        exit.grid(row=9, column=0, padx=1,pady=1)
        exit.config(bg="#540000", fg="#d3d4d4")

        #if sys.exit():
        #print("Getting out...")


if __name__ == "__main__":
    root = Tk()
    root.geometry('728x260+600+100')
    root.title("G E O M E T R Y")
    #root.iconbitmap("..//fotos/favicon0.ico")
    # fondo = PhotoImage(file="..//fotos/f4.png")
    # LabFondo = Label(root, image=fondo).place(x=0,y=0)
    #root = Frame(root)
    #root.pack()
    root.config(bg="#dfdfdf")

    # variable
    number1 = StringVar()
    number2 = StringVar()
    number3 = StringVar()

    # fonts:
    font = ("Helvetica",10)

    interface(root)

    root.mainloop()
