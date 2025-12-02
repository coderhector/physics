__project__: "calculate miles per gallon"
__description__: "physics class"
__author__: "Héctor Rodríguez"
__email__: "coderhector@gmail.com"
__version__: "0.0.1"
__date__: "2021/02/12"
__software__: "Python"
__site__: "Hecho en México"


from tkinter import *

print("* * * This program calculates mpg. * * *")

#    M a i n    C o n s t r u c t o r :
class Mpg:
    def __init__(self,D,U):
        self.miles_driven = D
        self.gallons_used = U

    def calculates(self):
        try:
            """
            >>> miles driven = 123
            >>> gallons used = 4
            miles per gallon = 30.75
            """
            return float(self.miles_driven / self.gallons_used)
        except ValueError:
            print("That got it values not are correct, try again!")
        except ZeroDivisionError:
            #return self.miles_driven / self.gallons_used
            print("No divide by 0!")
        finally:
            print("."*30,"calculations completed")

#  G r a p h i c    I n t e r f a c e :
def interface(root):

    #  R e q u e s t :
    def request():

        # Data by screen:
        #miles_driven = float(input("\nEnter miles driven : "))
        #gallons_used = float(input("Enter gallons used : "))
        D = float(number1.get())
        U = float(number2.get())

        # Call method:
        my_mpg = Mpg(D,U)
        res = my_mpg.calculates()
        #print("Miles per galon : %0.2f" % res)

        # L a b e l    R E S U L T :
        result = Label(root, text="%0.2f"% res, width=17, font=font_2)
        result.grid(row=3, column=1, padx=0, pady=0)
        result.config(bg="#dfdfdf", fg="#020134")

    #  C l e a r :
    def mclear():
        entry_1.delete(0,END)
        entry_2.delete(0,END)

    #  L a b e l,  E n t r y,  B u t t o n :
    if True:

        #    L a b e l s :
        m_g = Label(root, text="MILES PER GALLON", width=17, font=font_2)
        m_g.grid(row=0, column=0, padx=0, pady=0)
        m_g.config(bg="#020134", fg="white")

        m_d = Label(root, text="Miles Driven : ", width=17, font=font_2)
        m_d.grid(row=1, column=0, padx=0, pady=0)
        m_d.config(bg="#dfdfdf", fg="#020134")

        g_u = Label(root, text="Gallons Used : ", width=17, font=font_2)
        g_u.grid(row=2, column=0, padx=0, pady=0)
        g_u.config(bg="#dfdfdf", fg="#020134")

        m_x_g = Label(root, text="Miles per Gallon : ", width=17, font=font_2)
        m_x_g.grid(row=3, column=0, padx=0,pady=0)
        m_x_g.config(bg="#dfdfdf", fg="#020134")

        empty1 = Label(root, text=" ", width=17, font=font_2)
        empty1.grid(row=0, column=1, padx=0, pady=0)
        empty1.config(bg="#020134")

        empty2 = Label(root, text=" ", width=17, font=font_2)
        empty2.grid(row=3, column=1, padx=0, pady=0)
        empty2.config(bg="#dfdfdf")

        #    E n t r y :
        entry_1 = Entry(root, textvariable=number1, width=20, font=font_2)
        entry_1.grid(row=1, column=1, padx=0, pady=0)
        entry_1.config(bg="#dfdfdf", justify="center")

        entry_2 = Entry(root, textvariable=number2, width=20, font=font_2)
        entry_2.grid(row=2, column=1, padx=0, pady=0)
        entry_2.config(bg="#dfdfdf", justify="center")

        #    B u t t o n :
        exit = Button(root, text="X", width=5, font=font, command=root.destroy)
        exit.grid(row=0, column=2, padx=0, pady=0)
        exit.config(bg="red", fg="white")

        clear = Button(root, text="Clear", width=5, font=font, command=mclear)
        clear.grid(row=1, column=2, padx=0, pady=0)
        clear.config(bg="green", fg="white")

        calculate = Button(root, text="Cal", width=5, font=font, command=request)
        calculate.grid(row=3, column=2, padx=0, pady=0)
        calculate.config(bg="#ffb800", fg="#000000")


if __name__ == "__main__":
    root = Tk()
    root.geometry("340x150+100+100")
    root.title("Calculate Miles per Gallon")

    # variable:
    number1 = StringVar()
    number2 = StringVar()

    # fonts:
    font = ("Helvetica",8)
    font_2 = ("Helvetica",10)

    interface(root)

    root.mainloop()
