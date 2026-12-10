## Overview

The enhanced convection and moisture associated with the Madden-Julian Oscillation (MJO) have global impacts, including modulating the Indian monsoon season, influencing tropical cyclone activity, and dynamically altering jet stream patterns, resulting in increased flooding and drought events in the United States. As such, forecasting the eastward propagation of the MJO is imperative to understanding its global impacts.  The code in this repository contains Outgoing Longwave Radiation (OLR), Precipitable Water Content (PWC), and Revised Real-time Multivariate Index (RMM-r) data spanning from 1979-2022 (see "Data" folder).  Using these, MJO events are classified and then analyzed across three distinct longitudinal bands.  The goal is to determine the role of moisture preconditioning in the eastward propagation of the MJO (i.e., does enhanced moisture precede the enhanced convection?)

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

![Map Domain](/Figures/Map_Domain.png)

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

![OLR Anomaly](/Figures/OLR_Anomaly.png)

Of note is that negative OLR anomalies correspond to enhanced convection, while positive OLR anomalies correspond to diminished convection. 

## PWC Anomalies

Using the same 28 events, the following Hovmöller plot for PWC anomalies can be examined:

![PWC Anomaly](/Figures/PWC_Anomaly.png)

Here, positive PWC anomalies correspond to enhanced moisture content, while negative PWC anomalies correspond to diminished moisture content.  

## Correlations

#The Hovmoller plots offer limited analysis in examining the moisture preconditioning hypothesis; however, they did demonstrate that there is a relationship present between moisture and convection among all 28 events.  To examine whether or not individual MJO episodes exhibit this same uniform moisture–convection relationship, lead–lag correlations can be computed separately for each classified event across the three longitudinal bands. To elucidate this analysis, Pearson Correlation Statistics1 are employed. The Pearson Correlation coefficient, r, measures the linear correlation between two sets of data. To employ this statistical approach to the analysis, a convection index 

$$
C^{\prime}(t)
$$

is defined so that positive values correspond to enhanced convection (that is, negative OLR anomalies).  That is,

$$
C^{\prime}(t) = -OLR^{\prime}(t)
$$

so that the Pearson Correlation coefficient can be computed as

$$
r(lag) = corr \left[PWC^{\prime}(t), C^{\prime}(t + lag) \right]
$$

Results are shown below:

![Moisture-Convection Lag Correlations](/Figures/Moisture-Convection_Lag_Correlations.png)

For more details, see the file: "The Role of Moisture Preconditioning in the Eastward Propagation of the MJO"

