#This will walk through how to plot a simple Wheeler-Hendon plot for events chosen

#From the script "Event_Classifier.py" mjo_events gives the date, rmm1, rmm2, the phase, the amplitude, and the event_id

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import xarray as xr

# Let's just plot one of them to get an idea of this
    #We'll do a Wheeler-Hendon plot

#Lets do event_id = 14056 (or whatever chosen event you want)

event_14056 = mjo_events.loc[15674:15720] #Gotta figure out the indices manually :(

print(event_14056)

#Now plot rmm1 vs rmm2 for this event 

rmm1_14056 = mjo_events["rmm1"].loc[15674:15720]
rmm2_14056 = mjo_events["rmm2"].loc[15674:15720]

fig, ax = plt.subplots(figsize = (5, 5))
ax.plot(rmm1_14056, rmm2_14056, color = "blue", linestyle = "-", marker = "o", ms = 2, zorder = 3)
ax.axhline(0, color = "black", alpha = 0.5)
ax.axvline(0, color = "black", alpha = 0.5)

#These create the phase lines

x_p = [-4, -3, -2, -1, 0, 1, 2, 3, 4] 
y_p = [-4, -3, -2, -1, 0, 1, 2, 3, 4]

f_x_p = 1*x_p 
f_y_p = 1*y_p

ax.plot(f_x_p, f_y_p, color = "black", alpha = 0.5)

x_n = [-4, -3, -2, -1, 0, 1, 2, 3, 4]
y_n = [4, 3, 2, 1, 0, -1, -2, -3, -4]

ax.plot(x_n, y_n, color = "black", alpha = 0.5)

#This creates the RMM amp circle

from matplotlib.patches import Circle
circle = Circle((0, 0), 1, color = "black", alpha = 0.5, fill = False)  
ax.add_patch(circle)
ax.set_aspect("equal")


ax.set_xlim(-4, 4)
ax.set_ylim(-4, 4)

ax.set_xlabel("RMM1")
ax.set_ylabel("RMM2")
ax.set_title("RMM Event Example: 11/30/21 - 1/14/22")


#This will label the events every 10 days on the plot
event_subset = mjo_events.loc[15674:15720]

label_frequency = 10  

for i in range(0, len(event_subset), label_frequency):
  x_val = event_subset["rmm1"].iloc[i]
  y_val = event_subset["rmm2"].iloc[i]

 
  date_str = str(event_subset["date"].iloc[i])[5:10]  

  ax.text(x_val + 0.08, y_val + 0.08, date_str, fontsize = 8, color = "darkblue", alpha = 0.8)


plt.show()
