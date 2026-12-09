#This code plots the map domain for the study period of MJO propagation
#Need cartopy and matplotlib

import cartopy 
import cartopy.crs as ccrs
import matplotlib.pyplot as plt


proj = ccrs.Mercator(central_longitude = 130, min_latitude = -15, max_latitude = 15)
fig, ax = plt.subplots(figsize = (8, 6), subplot_kw = {"projection":proj}, constrained_layout = True)

ax.set_extent([60, 200, -15, 15], crs = ccrs.Geodetic())

#Add in the land and coastline features
ax.add_feature(cartopy.feature.LAND, color = "green", alpha = 0.75)  
ax.coastlines(color = "black", linewidth = 0.5)  
ax.add_feature(cartopy.feature.BORDERS)
ax.add_feature(cartopy.feature.OCEAN, color = "cyan", alpha = 0.2)

gl = ax.gridlines(draw_labels = True)

#-15 to 15 latitude
ax.plot([105, 105], [-15, 15], color = "black", transform = ccrs.Geodetic())
ax.plot([150, 150], [-15, 15], color = "black", transform = ccrs.Geodetic())

#This text creates lines that separate the three regions of interest for the MJO propagation: Indian Ocean, Maritime Continent, and Pacific Ocean
ax.text(82.5, -13.1, "1", color = "black", weight = "bold", transform = ccrs.Geodetic())
ax.text(127.5, -13.1, "2", color = "black", weight = "bold", transform = ccrs.Geodetic())
ax.text(175, -13.1, "3", color = "black", weight = "bold", transform = ccrs.Geodetic())

plt.show()
