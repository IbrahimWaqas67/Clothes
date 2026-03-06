import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import tkinter as tk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
CruiseShip=pd.read_csv("Clothes.csv")
pip=tk.Tk()
pip.title ("Graphs")
kiDDo=plt.figure()
plt.hist(CruiseShip["GROSS AMT"],bins=67,alpha=0.9)
plt.xlabel("GROSS AMT")
plt.ylabel("COUNT")
OnionRings=FigureCanvasTkAgg (kiDDo,master=pip)
OnionRings.draw ()
OnionRings.get_tk_widget ().pack(side="left")
Repository=CruiseShip["Style"].value_counts().head(6)
CheesePuffs=plt.figure ()
plt.pie (Repository,labels=Repository.index,autopct="%1.1f%%")
CandyCorn=FigureCanvasTkAgg (CheesePuffs,master=pip)
CandyCorn.draw ()
CandyCorn.get_tk_widget ().pack(side="right")
pip.mainloop()