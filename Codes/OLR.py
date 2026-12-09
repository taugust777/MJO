#This code walks through opening the OLR data obtained 

#Open the OLR stuff

import xarray as xr

OLR_Data = xr.open_dataset("Your_File_Path")

#Now we get the lat and longs 

OLR_Range = OLR_Data.sel(lat = slice(15, -15), lon = slice(60, 200)) #Or whatever your bounds are


#Now, we calculate anomaly
#OLR_anom = OLR - OLR_climatology

OLR_daily = OLR_Range.resample(time = "1D").mean()

OLR_climatology = OLR_daily.groupby("time.dayofyear").mean("time")

OLR_anomaly = OLR_daily.groupby("time.dayofyear") - OLR_climatology

OLR_composites = []

for idx, row in event_summary.iterrows():
   #The issue: need to find the middle date of each event so that way can do the +/- 22 days 
    #So can first pick the start and end date
    
    start = pd.to_datetime(row["start_date"])
    end = pd.to_datetime(row["end_date"])

    # Then take the start date - end date, divide by 2, and add to the start date
    middle_date = start + (end - start) / 2

    #Then do the 22 before and after that middle point
    window = OLR_anomaly.sel(time = slice(middle_date - np.timedelta64(22, "D"), middle_date + np.timedelta64(22, "D")))

    #Check to make sure each has the +22 to -2 days lag here
    if len(window.time) == 45:
        window = window.assign_coords(time = np.arange(-22, 23))
        OLR_composites.append(window)


OLR_composite = xr.concat(OLR_composites, dim = "event").mean("event")


OLR_composite = OLR_composite.rename({"time": "lag"})

print(OLR_composite)

#__________________________________________________________________________________________________
#Average across latitude (-15 to 15) to get a 2D array (time vs lon)
OLR_hovmoller = OLR_composite["olr"].mean(dim = "lat")

#Plot using xarray's built-in 2D plotter
plt.figure(figsize = (5, 5))
OLR_hovmoller.plot(x = "lon", y = "lag", cmap = "RdBu_r", cbar_kwargs = {"label": "OLR Anomaly (W/m^2)"})

plt.title("OLR Anomaly Composite")
plt.xlabel("Longitude")
plt.ylabel("Lag (Days relative to event center)")
#plt.ylim(-20, 20)

plt.show()

