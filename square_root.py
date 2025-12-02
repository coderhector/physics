__project__: "calculate square root."
__description__: "Math class"
__author__: "Héctor Rodríguez"
__email__: "coderhector@gmail.com"
__version__: "0.0.1"
__date__: "2020/03/31"
__software__: "Python"
__site__: "Hecho en México"


from tkinter import *
import math
import sys

#  Graphic by console:
if True:
	print("*"*100)
	print("*** S q u a r e    R o o t . . . ***")
	print(">>> math.sqrt(9) = 3.0\n>>> math.sqrt(25) = 5.0")
	print("-"*100)


#  M a i n    C o n s t r u c t o r :
class Math():
	def __init__(self,value):
		self.x = value

	""" function math """
	def square_root(self):
		"""
		>>> math.sqrt(9)
		3.00
		>>> math.sqrt(25)
		5.00
		"""
		if self.x >= 0:
			return math.sqrt(self.x)

#  G r a p h i c    I n t e r f a c e :
def interface(root):

	#  R e q u e s t :
	def request():

		lista = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ*/+-#$%&=?")
		#lista = list("0123456789.")

		# Data by screen:
		value = number.get()

		from tkinter import messagebox

		# Validation:
		while len(value) == 0:
			print("*"*100)
			print("Don't data by User!...")
			print("Data no valid, Numbers Only!...")
			messagebox.showwarning("Don't data by User!","Data no valid, Numbers Only!")
			break

		for i in value:
			if i in lista:
				print("*"*100)
				print("Data no valid, Numbers Only!...")
				messagebox.showinfo(title="Data no valid",message="NUMBERS ONLY! ")
				break

			else:
				# Data by screen:
				value = float(number.get())

				# Call method:
				my_root = Math(value)
				res = my_root.square_root()
				print("Ok!...%0.2f" % res)

				# L a b e l    R E S U L T :
				result_res = Label(root, text=("%0.2f" % res), width=17, font=font_2)
				result_res.grid(row=2, column=0, padx=1, pady=1)
				result_res.config(bg="#dfdfdf", fg="#020134")
				break

	#  C l e a r :
	def mclear():
		entry.delete(0,END)

	#  L a b e l :
	root_txt = Label(root, text="SQUARE ROOT", width=17, font=font_2)
	root_txt.grid(row=0, column=0, padx=0, pady=0)
	root_txt.config(bg="#020134", fg="white")

	empty = Label(root, text=" ", width=17, font=font_2)
	empty.grid(row=2, column=0, padx=0, pady=0)
	empty.config(bg="#dfdfdf")

	#  E n t r y :
	entry = Entry(root, textvariable=number, width=20, font=font_2)
	entry.grid(row=1, column=0, padx=0, pady=0)
	entry.config(bg="#dfdfdf", justify="center")

	#  B u t t o n :
	exit = Button(root, text="X", fg='red', width=5, font=font, command=root.destroy)
	exit.grid(row=0,column=1)
	exit.config(bg="red", fg="white")

	#if False == exit:
		#sys.exit("Going out...")


	clear = Button(root, text="Clear", fg='green', width=5, font=font, command=mclear)
	clear.grid(row=1,column=1)
	clear.config(bg="green", fg="white")

	calculate = Button(root, text="Res", width=5, font=font, command=request)
	calculate.grid(row=2, column=1, padx=0,pady=0)
	calculate.config(bg="#ffb800", fg="#000000")



if __name__ == "__main__":
	root = Tk()
	root.geometry('300x100+1000+200')
	root.title("SQUARE ROOT")
	#root.iconbitmap("favicon0.ico")

	# variable:
	number = StringVar()

	# fonts:
	font = ("Helvetica",8)
	font_2 = ("Helvetica",10)

	interface(root)

	root.mainloop()
