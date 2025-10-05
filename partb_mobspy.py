from mobspy import BaseSpecies, Simulation, Zero, u, New
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

y_data = np.array([1.2, 1.8, 2, 2.6, 2.8, 3.8, 4.3, 5.8, 6.3, 9, 10.1, 10, 9.8, 10.2, 10.34, 10.3, 10.4, 10.5])
x_data=np.array([0.5,0.8,1.9,2.2,2.4,2.6,3.7,4.5,6,8,9.7,10.6,12.5,14.5,17,19,21,23])

#E coli, Nutrients
Ecoli, Nutrients = BaseSpecies()

volume = 1 * u.milliliter

Nutrients(100000/volume)
Ecoli(10000/volume)
#Nutrients(203/volume)
#Ecoli(25/volume)

Ecoli + Nutrients >> Ecoli + Ecoli [0.000009 / (1/u.milliliter * u.hour)]
#Ecoli + Nutrients >> Ecoli + Ecoli [0.002 / (1/u.liter * u.hour)]


Sim = Simulation(Ecoli | Nutrients)
Sim.volume = volume
Sim.unit_y=1 / volume
Sim.run(duration= 23 * u.hour, unit_y=1 / volume, simulation_method="deterministic")
T=Sim.results["Time"]
B=Sim.results["Ecoli"]
B[0]=np.array(B[0])
B[0]=B[0]*0.00009
#B[0]=B[0]*0.04
#print(B[0])


plt.plot(x_data, y_data, 'o', label='Experimental Data') 
plt.plot(T[0], B[0],'-', label='Guessed Parameter Data')
plt.title('E. Coli Growth')
plt.xlabel('Time (hrs)')
plt.ylabel('OD 600nm')
plt.legend()
plt.grid(True)
plt.show()

sns.set_theme(style="darkgrid")

sns.scatterplot(x=x_data, y=y_data,label='Experimental Data')
sns.lineplot(x=T[0], y=B[0], color='red', label='Guessed Parameter Data')
plt.title('E. Coli Growth')
plt.xlabel('Time (hrs)')
plt.ylabel('OD 600nm')
plt.legend()
plt.grid(True)
plt.show()
