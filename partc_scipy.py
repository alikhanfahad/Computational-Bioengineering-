from mobspy import BaseSpecies, Simulation, Zero, u, New
import matplotlib.pyplot as plt
from scipy.optimize import minimize
import numpy as np
import seaborn as sns

y_data = np.array([1.2, 1.8, 2, 2.6, 2.8, 3.8, 4.3, 5.8, 6.3, 9, 10.1, 10, 9.8, 10.2, 10.34, 10.3, 10.4, 10.5])
x_data=np.array([0.5,0.8,1.9,2.2,2.4,2.6,3.7,4.5,6,8,9.7,10.6,12.5,14.5,17,19,21,23])



def run_ecoli_simulation(parameters_list,time):
    E0,N0,kgrowth,alpha=parameters_list
    Ecoli, Nutrients = BaseSpecies()

    volume = 1 * u.milliliter
   
    Nutrients(N0/volume)
    Ecoli(E0/volume)

    Ecoli + Nutrients >> Ecoli + Ecoli [kgrowth / (1/u.milliliter * u.hour)]

    Sim = Simulation(Ecoli | Nutrients)
    Sim.volume = volume
    Sim.unit_y=1 / volume
    Sim.run(duration= 23 * u.hour, unit_y=1 / volume, simulation_method="deterministic")
    A=Sim.results["Time"] 
    B=Sim.results["Ecoli"]
    interpolated_counts = np.interp(time, A[0], B[0])
    #A=np.array(A)
    #B=np.array(B)
    #Sim.run(duration=max(time) * u.hour, simulation_method="deterministic")

    return alpha * interpolated_counts

def objective_function(parameters_list):
    od=run_ecoli_simulation(parameters_list,x_data)
    error = np.sum((od - y_data)**2)
    return error

initial_guess = [10, 200, 0.05,0.1]
result = minimize(objective_function , initial_guess , method='Nelder-Mead')
best_fit_params = result.x
print(f"Best fit (E0, N0, kgrowth, alpha): {best_fit_params}")


Best_fit =[2.51767883e+01, 2.03165801e+02 ,2.08923017e-03 ,4.54718633e-02]
y_fit = run_ecoli_simulation(Best_fit, x_data)
plt.plot(x_data, y_data, 'o', label='Experimental Data') 
plt.plot(x_data, y_fit, '-', label='Fitted Model') 
plt.title('E. Coli Growth')
plt.xlabel('Time (hrs)')
plt.ylabel('OD 600nm')
plt.legend()
plt.grid(True)
plt.show()



sns.set_theme(style="darkgrid")

sns.scatterplot(x=x_data, y=y_data, label='Experimental Data')
sns.lineplot(x=x_data, y=y_fit, color='red', label='Fitted Data')
plt.title('E. Coli Growth')
plt.xlabel('Time (hrs)')
plt.ylabel('OD 600nm')
plt.legend()
plt.grid(True)
plt.show()