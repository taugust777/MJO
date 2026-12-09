#This code loads the PWC data directly from the NOAA Thredds database (URL)

#years
years = range(1979, 2023)
datasets = []

for y in years:
    #url = f"https://psl.noaa.gov/thredds/catalog/Datasets/ncep.reanalysis/Dailies/surface/pr_wtr.eatm.{y}.nc"
    url = f"https://psl.noaa.gov/thredds/dodsC/Datasets/ncep.reanalysis/Dailies/surface/pr_wtr.eatm.{y}.nc"
    ds_year = xr.open_dataset(url)
    #Slice region immediately for each year to keep memory low
    ds_sub = ds_year.sel(lat = slice(15, -15), lon = slice(60, 200))
    datasets.append(ds_sub)

#Concatenate cleanly along the time dimension
pr_wtr_data = xr.concat(datasets, dim="time")

#Now pull final region range and load it into memory
TP_Range = pr_wtr_data["pr_wtr"].load()


#Now, we calculate anomaly
#TP_anom = TP - TP_climatology

TP_daily = TP_Range.resample(time = "1D").mean()

TP_climatology = TP_daily.groupby("time.dayofyear").mean("time")

TP_anomaly = TP_daily.groupby("time.dayofyear") - TP_climatology


TP_composites = []

for idx, row in event_summary.iterrows():
   #The issue: need to find the middle date of each event so that we can do the +/- 22 days 
    #So can first pick the start and end date
    
    start = pd.to_datetime(row["start_date"])
    end = pd.to_datetime(row["end_date"])

    #Then take the start date - end date, divide by 2, and add to the start date
    middle_date = start + (end - start) / 2

    #Then do the 22 before and after that middle point
    window = TP_anomaly.sel(time = slice(middle_date - np.timedelta64(22, "D"), middle_date + np.timedelta64(22, "D")))

    #Check to make sure each has the +22 to -22 days lag here
    if len(window.time) == 45:
        window = window.assign_coords(time = np.arange(-22, 23))
        TP_composites.append(window)


TP_composite = xr.concat(TP_composites, dim = "event").mean("event")


TP_composite = TP_composite.rename({"time": "lag"})


print(TP_composite)

#________________________________________________________________________________________________
#Compute the Hovmöller data into memory first
TP_hovmoller = TP_composite.mean(dim = "lat").compute()

#Now plot
plt.figure(figsize = (5, 5))
TP_hovmoller.plot(x = "lon", y = "lag", cmap = "RdBu_r", cbar_kwargs = {"label" : "PWC Anomaly (kg/m^2)"})

plt.title("PWC Anomaly Composite")  
plt.xlabel("Longitude")
plt.ylabel("Lag (Days relative to event center)")

plt.show()
