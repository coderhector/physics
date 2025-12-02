__project__: "calculate speed."
__description__: "physics class"
__author__: "Héctor Rodríguez"
__email__: "coderhector@gmail.com"
__version__: "0.0.1"
__date__: "2018/04/02"
__software__: "Python"
__site__: "Hecho en México"


from tkinter import *
print("Here tkinter...")

#  G r a p h i c    I n t e r f a c e :
def interface(root):

	#  R e q u e s t :
	def request():

		# Data by screen:
		my_d = float(distance_X.get())
		my_t = float(time_X.get())

		"""Check divide by cero """
		speed = my_d/my_t
		#distance_X.insert(0,speed)
		"""
		>>> my_d = 100
		>>> my_t = 9.89
		>>> speed = my_d/my_t
		speed = 10.11
		"""

		# L a b e l    R E S U L T :
		result = Label(root, text=("%.2f" % speed), width=13, font=(H10))
		result.grid(row=3,column=1, padx=0, pady=0)
		result.config(bg="#dfdfdf", fg="#020134")

	#  C l e a r :
	def mclear():
		my_distance.delete(0,END)
		my_time.delete(0,END)

	#  L a b e l,  E n t r y,  B u t t o n :
	if True:

		#    L a b e l :
		#Label(root, text='Welcome to physics', fg='red', font=(H10)).grid(row=0, column=0)
		vel = Label(root, text='speed', width=17, fg='blue', font=(H10))
		vel.grid(row=0, column=0, padx=0, pady=0)
		vel.config(bg="#020134", fg="white")

		go = Label(root, text=' ', width=13, font=(H10))
		go.grid(row=0, column=1, padx=0, pady=0)
		go.config(bg="#020134")

		distance = Label(root, text='Distance mts. : ', width=17, fg='blue', font=(H10))
		distance.grid(row=1, column=0, padx=0, pady=0)
		distance.config(bg="#dfdfdf", fg="#020134")

		time = Label(root, text='Time sec. : ', width=17, fg='blue', font=(H10))
		time.grid(row=2, column=0, padx=0, pady=0)
		time.config(bg="#dfdfdf", fg="#020134")

		speed = Label(root, text="SPEED is : ", width=17, font=(H10))
		speed.grid(row=3, column=0, padx=0, pady=0)
		speed.config(bg="#dfdfdf", fg="#020134")

		empty = Label(root, text=" ", width=15)
		empty.grid(row=3, column=1, padx=0, pady=0)
		empty.config(bg="#dfdfdf")

		nomenclature = Label(root, text="m./s.", width=5, font=(H8))
		nomenclature.grid(row=3, column=2, padx=0, pady=0)
		nomenclature.config(bg="#dfdfdf", fg="#020134")

		#    E n t r y :
		my_distance=Entry(root, textvariable=distance_X, width=15, font=(H10))
		my_distance.grid(row=1, column=1, padx=0, pady=0)
		my_distance.config(bg="#dfdfdf", fg="#020134", justify="center")

		my_time = Entry(root, textvariable=time_X, width=15, font=(H10))
		my_time.grid(row=2, column=1, padx=0, pady=0)
		my_time.config(bg="#dfdfdf", fg="#020134", justify="center")

		#    B u t t o n :
		exit = Button(root, text="X", font=(H8), command=root.destroy, width=5)
		exit.grid(row=0, column=2, padx=0, pady=0)
		exit.config(bg="red", fg="white")

		clear = Button(root, text="Clear", font=(H8), command=mclear, width=5)
		clear.grid(row=1, column=2, padx=0, pady=0)
		clear.config(bg="green", fg="white")

		calculate = Button(root, text='Cal', font=(H8), command=request, width=5)
		calculate.grid(row=2, column=2, padx=0, pady=0)
		calculate.config(bg="#ffb800", fg="#000000")


if __name__ == "__main__":
	root = Tk()
	root.geometry('460x200+100+100')
	root.title('* * *  S P E E D  * * *')

	# variable:
	distance_X = StringVar()
	time_X = StringVar()

	# fonts:
	H10 = "Helvetica", 10,"bold"
	H8 = "Helvetica", 8,"bold"
	H6 = "Helvetica", 6,"bold"


	interface(root)

	root.mainloop()
