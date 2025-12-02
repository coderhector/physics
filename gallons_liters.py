__project__: "calculate gallons - liters"
__description__: "physics class"
__author__: "Héctor Rodríguez"
__email__: "coderhector@gmail.com"
__version__: "0.0.1"
__date__: "2020/07/06"
__software__: "Python"
__site__: "Hecho en México"


from tkinter import *

print("* * * This program calculate Gallons - Liters. * * *")

#  M a i n    c o n s t r u c t o r :
class Gallons():
    def __init__(self,gallons):
        self.gallons = gallons

    def liters_gallons(self):
        """
        >>> Gallons = 100
        'Liters = 378.50'
        """
        paridad = 3.785
        return self.gallons * paridad


#  G r a p h i c    I n t e r f a c e :
def interface(root):

    #  R e q u e s t :
    def request():

        # Data by screen:
        gallons = float(number.get())

        # Call method:
        my_gallons = Gallons(gallons)
        res = my_gallons.liters_gallons()

        # L a b e l    R E S U L T :
        Result = Label(root, text=("%0.2f" % res), width=17, font=font_2)
        Result.grid(row=2, column=1, padx=1, pady=1)
        Result.config(bg="#dfdfdf", fg="#020134")

	#  C l e a r :
    def mclear():
        entry.delete(0,END)

    #  L a b e l,  E n t r y,  B u t t o n :
    if True:

        #    L a b e l :
        gallons_liters = Label(root, text="GALLONS-LITERS", width=17, font=font_2)
        gallons_liters.grid(row=0, column=0, padx=0, pady=0)
        gallons_liters.config(bg="#020134", fg="white")

        gallons = Label(root, text="Gallons", width=17, font=font_2)
        gallons.grid(row=1, column=0, padx=0, pady=0)
        gallons.config(bg="#dfdfdf", fg="#020134")

        liters = Label(root, text="Liters", width=17, font=font_2)
        liters.grid(row=2, column=0, padx=0, pady=0)
        liters.config(bg="#dfdfdf", fg="#020134")

        empty = Label(root, text=" ", width=17, font=font_2)
        empty.grid(row=0, column=1, padx=0, pady=0)
        empty.config(bg="#020134")

        empty_2 = Label(root, text=" ", width=17, font=font_2)
        empty_2.grid(row=2, column=1, padx=0, pady=0)
        empty_2.config(bg="#dfdfdf")

        #    E n t r y :
        entry = Entry(root, textvariable=number, width=20, font=font_2)
        entry.grid(row=1, column=1, padx=0, pady=0)
        entry.config(bg="#dfdfdf", justify="center")

        #    B u t t o n :
        exit = Button(root, text="X", width=5, font=font, command=root.destroy)
        exit.grid(row=0, column=2, padx=0,pady=0)
        exit.config(bg="#af0101", fg="#ffffff")

        clear = Button(root, text="Clear", width=5, font=font, command=mclear)
        clear.grid(row=1, column=2, padx=0,pady=0)
        clear.config(bg="#026b0d", fg="#ffffff")

        calculate = Button(root, text="Cal", width=5, font=font, command=request)
        calculate.grid(row=2, column=2, padx=0,pady=0)
        calculate.config(bg="#b18543", fg="#ffffff")


if __name__ == "__main__":
    root = Tk()
    root.geometry("340x150+100+100")
    root.title("Calculate Gallons - Liters")

    # variable
    number = StringVar()

    # fonts:
    font = ("Helvetica",8)
    font_2 = ("Helvetica",10)

    # realizar pruebas:
    #import doctest # modulo
    #doctest.testmod() # metodo

    interface(root)

    root.mainloop()
