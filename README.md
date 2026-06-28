\# ERCOT 4CP Peak Demand Forecasting ⚡



\## Overview

A machine learning pipeline designed to predict ercot grid load by hour , with a emphasis on predicting the Four Coincident Peak (4CP) events for the ERCOT power grid. 



In the ERCOT market, transmission charges for the entire year are calculated based on a facility's power usage during the single highest 15-minute interval of grid demand in June, July, August, and September. By accurately forecasting these peak intervals, this model enables power utilities (like GVEC) and large industrial manufacturing plants to optimize load management. Anticipating these peaks allows facilities to proactively power down non-essential systems, directly translating to massive cost savings on annual transmission matrix calculations.



\## Data \& Methodology

\* \*\*Dataset:\*\* Hourly ERCOT grid demand and historical weather data from 2020–2025.

\* \*\*Data Engineering:\*\* Automated cleaning and preprocessing of raw grid and weather data, handling missing values and mismatched timestamps.

\* \*\*Feature Engineering:\*\* Captured complex seasonal and cyclical trends by engineering time-based features using trigonometric functions (sine/cosine transformations of hours and months).

\* \*\*Modeling:\*\* Utilized \*\*XGBoost\*\* to handle non-linear relationships and high-dimensional time-series data. 



\## Project Structure

```text

├── data/                   # Raw and processed datasets (ignored in git) weather and grid load

├── notebooks/ 

│   └── main.ipynb          # Model training, exploratory data analysis, and evaluation

├── src/

│   └── weather\_cleaner.py  # Modularized data cleaning function for weather data

├── README.md

└── requirements.txt

