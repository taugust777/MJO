#This code walks through how the events are classified

#First load in the event classification stuff
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import xarray as xr


#Load in the RMM data obtained
RMM_data = pd.read_csv("Your_RMM_File_Path", sep = r"\s+")

RMM_data["date"] = pd.to_datetime(RMM_data["date"], format = "%HZ%d%b%Y")  
#print(RMM_data)

#Create the amplitude variable
#Just amp = sqrt((RMM1^2)+(RMM2)^2)

amplitude = np.sqrt((RMM_data["rmm1"])**2 + (RMM_data["rmm2"])**2)
#print(amplitude)


#Events will be classified based on the following three criteria:
    #1. The amplitude is greater than or equal to 1
    #AND
    #2. The event lasts for longer than 45 days
    #AND
    #3. The MJO propagates through at least 3 phases

#Note that these selection criteria can be adjusted and changed

RMM_data["amplitude"] = amplitude

#Calculate phase on the original dataframe first (creates the 8 phases in MJO propagation)
angles = np.arctan2(RMM_data["rmm2"], RMM_data["rmm1"])
phase = np.ceil((angles + np.pi) / (np.pi / 4)).astype(int)
RMM_data["phase"] = np.where(phase == 0, 8, phase)

#Then filter for amplitude >= 1 (or chosen amp criteria)
amp_criteria = RMM_data["amplitude"] >= 1

# Next, gotta calculate contiguous block lengths where amp >= 1
block_ids = (~amp_criteria).cumsum()
block_lengths = amp_criteria.groupby(block_ids).transform("sum")

#Filter for rows that meet both amp >= 1 and duration >= 45 days
duration_mask = (45 <= block_lengths) 
valid_mask = amp_criteria & (duration_mask)
mjo_events = RMM_data[valid_mask].copy()

#Create these event IDs (inherits the phase column now)
mjo_events["event_id"] = (~valid_mask).cumsum()[valid_mask]

#Filter for events spanning at least 3 distinct phases
phase_counts = mjo_events.groupby("event_id")["phase"].nunique()
valid_event_ids = phase_counts[phase_counts >= 3].index

#Final filtered DataFrame containing full event trajectories
final_propagating_events = mjo_events[mjo_events["event_id"].isin(valid_event_ids)]


event_summary = mjo_events.groupby("event_id").agg(start_date = ("date", "first"), end_date = ("date", "last"), duration = ("date", "count"), max_amp = ("amplitude", "max"))

print(event_summary)
#This event summary gives info about all the classified mjo events using the criteria selected
