## Overview

The enhanced convection and moisture associated with the Madden-Julian Oscillation (MJO) have global impacts, including modulating the Indian monsoon season, influencing tropical cyclone activity, and dynamically altering jet stream patterns, resulting in increased flooding and drought events in the United States. As such, forecasting the eastward propagation of the MJO is imperative to understanding its global impacts.  The code in this repository contains Outgoing Longwave Radiation (OLR), Precipitable Water Content (PWC), and Revised Real time Multivariate Index (RMM-r) data spanning from 1979-2022 (see "Data" folder).  Using these, MJO events are classified and then analyzed across three distinct longitudinal bands.

## Event Classification

MJO events are classified on the three criteria listed below:
1. The RMM-r amplitude has a value greater than one
2. The MJO event must persist for at least 45 days
3. The MJO event must propagate through at least three phases

## Domain

The three longitudinal bands used here are
1. The Indian Ocean: 60◦E − 105◦E
2. The Maritime Continent: 105◦E − 150◦E
3. The Pacific Ocean: 150◦E − 200◦E

## Methods

For each MJO event identified, the OLR and PWC anomalies are computed as follows:

$$
OLR^{\prime} = OLR - \overline{OLR}
$$

$$
PWC^{\prime} = PWC - \overline{PWC}
$$

where primes represent the anomalies and the overbars represent the climatological means from 1979-2022.  Then,  for each event, the center date, $t_{0}$, is extracted as follows:

$$
t_{0} − 22 \dots t_{0} \dots t_{0} + 22
$$

in which the selected events are averaged together.  Finally, Pearson correlation statistics can be utilized by isolating individual
events, which allows the relationships between moisture and convection in the three longitude bands of interest to be discerned.

## OLR Anomalies

Upon using the established classification criteria, 28 MJO events are identified from 1979-2022.  Below is the plot for the OLR anomaly:


