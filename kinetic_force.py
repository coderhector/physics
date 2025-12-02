__project__: "calculate kinetic force"
__description__: "physics class"
__author__: "Héctor Rodríguez"
__email__: "coderhector@gmail.com"
__version__: "0.0.1"
__date__: "2021/02/12"
__software__: "Python"
__site__: "Hecho en México"

from tkinter import *
from tkinter import messagebox

print("* * * This program calculate the kinetic energy of a object in movement. * * *")

class KineticForce():
    def __init__(self,m,v):
        self.m = m
        self.v = v

    def calculate(self):
        """
        >>> mass_kg = 100
        >>> speed_mts/sec = 10.11
        Object has it = 5110.60 joules
        """
        return 0.5 * self.m * self.v * self.v

#  G r a p h i c    I n t e r f a c e :
def interface(root):

    #  R e q u e s t :
    def request():
        lista = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ*/,;:.+-#$%&""''=?")
        lista_2 = list("0123456789.")
        lista_3 = [0,1,2,3,4,5,6,7,8,9]

        # Initialice empty list:
        dat = []

        #    D a t a    b y    s c r e e n :
        try:
            #    m a s s :
            m = number1.get()
            dat.append([j for i in m for j in lista if i == j])
            m = float(number1.get())
            if m == 0:
                print(">>> No ceros, No string!\n>>> Get numbers, please...\n")
                messagebox.showinfo("Not data valid", message="No ceros, No string!\nGet numbers, please...")
            print("\n>>> Mass = ",m,"kg.")

            #    s p e e d :
            v = number2.get()
            dat.append([y for x in v for y in lista if x == y])
            v = float(number2.get())
            if v == 0:
                print(">>> No ceros, No string!\n>>> Get numbers, please...\n")
                messagebox.showinfo("Not data valid", message="No ceros, No string!\nGet numbers, please...")
            print(">>> Speed = ",v,"m/sec.")
        except ValueError:
            #    L a b e l    R E S U L T    E R R O R :
            Result = Label(root, text=("Error",dat), width=17, font=font_2)
            Result.grid(row=3, column=1, padx=1, pady=1)
            Result.config(bg="#dfdfdf", fg="red")



        # Call method:
        my_KineticForce = KineticForce(m,v)
        res = my_KineticForce.calculate()
        #print("Object has it : "+str(res)+" joules of energy.")

        #  L a b e l    R E S U L T    N O R M A L :
        Result = Label(root, text=("%0.2f" % res), width=17, font=font_2)
        Result.grid(row=3, column=1, padx=1, pady=1)
        Result.config(bg="#dfdfdf", fg="#020134")
        print(">>> Energy =",res,"joules.\n")

    #  C l e a r :
    def mclear():
        entry_1.delete(0,END)
        entry_2.delete(0,END)

    #  L a b e l,  E n t r y,  B u t t o n :
    if True:

        #    L a b e l :
        FC = Label(root, text="KINETIC FORCE", width=17, font=font_2)
        FC.grid(row=0, column=0, padx=0, pady=0)
        FC.config(bg="#020134", fg="white")

        mass = Label(root, text="Mass kg. :", width=17, font=font_2)
        mass.grid(row=1, column=0, padx=0, pady=0)
        mass.config(bg="#dfdfdf", fg="#020134")

        speed = Label(root, text="Speed m/sec. :", width=17, font=font_2)
        speed.grid(row=2, column=0, padx=0, pady=0)
        speed.config(bg="#dfdfdf", fg="#020134")

        #print("Object has it : "+str(res)+" joules of energy.")
        speed = Label(root, text="Energy :", width=17, font=font_2)
        speed.grid(row=3, column=0, padx=0, pady=0)
        speed.config(bg="#dfdfdf", fg="#020134")

        empty = Label(root, text=" ", width=17, font=font_2)
        empty.grid(row=0, column=1, padx=0, pady=0)
        empty.config(bg="#020134")

        empty_2 = Label(root, text=" ", width=17, font=font_2)
        empty_2.grid(row=3, column=1, padx=0, pady=0)
        empty_2.config(bg="#dfdfdf")

        joules = Label(root, text=("joules"), width=4, font=font_2)
        joules.grid(row=3, column=2, padx=1, pady=1)
        joules.config(bg="#dfdfdf", fg="#020134")

        #    E n t r y :
        entry_1 = Entry(root, textvariable=number1, width=20, font=font_2)
        entry_1.grid(row=1, column=1, padx=0, pady=0)
        entry_1.config(bg="#dfdfdf", justify="center")

        entry_2 = Entry(root, textvariable=number2, width=20, font=font_2)
        entry_2.grid(row=2, column=1, padx=0, pady=0)
        entry_2.config(bg="#dfdfdf", justify="center")

        #    B u t t o n :
        exit = Button(root, text="X", width=5, font=font, command=root.destroy)
        exit.grid(row=0, column=2, padx=0,pady=0)
        exit.config(bg="red", fg="white")

        clear = Button(root, text="Clear", width=5, font=font, command=mclear)
        clear.grid(row=1, column=2, padx=0,pady=0)
        clear.config(bg="green", fg="white")

        calculate = Button(root, text="Cal", width=5, font=font, command=request)
        calculate.grid(row=2, column=2, padx=0,pady=0)
        calculate.config(bg="#ffb800", fg="#000000")


if __name__ == "__main__":
    root = Tk()
    root.geometry("340x150+100+100")
    root.title("calculate Kinetic Force")

    # variable:
    number1 = StringVar()
    number2 = StringVar()

    # fonts:
    font = ("Helvetica",8)
    font_2 = ("Helvetica",10)

    interface(root)

    root.mainloop()
