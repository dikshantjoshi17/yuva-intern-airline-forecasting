# International airline traffic and seasonal forecasts

The adjusted forecast reduced 1960 mean absolute error from 47,830 to 15,710 passengers per month. In 1958, slower growth made the simpler benchmark more accurate.

![Actual and predicted passenger traffic for 1960](chart4.png)

## Reproduce the analysis

Use Python 3.12 in this directory. On Windows run these commands in PowerShell.

```
python -m venv .venv
.venv/Scripts/python -m pip install -r requirements.txt
.venv/Scripts/python analysis.py
.venv/Scripts/python -m jupyter lab Traffic.ipynb
```

On macOS or Linux use python3 and .venv/bin/python. Run all cells from the top. The script and notebook each regenerate the CSV results and charts. Open Capstone.html locally and use the left and right arrow keys. Slides.ipynb contains the editable presentation.

## Task index

1. Fundamentals covers types, growth and sample statistics in section 01.
2. The lab validates dates and exports clean.csv in section 02.
3. Exploration checks quartiles and annual seasonality in section 03.
4. SQLite verifies pandas totals in section 04 and saves audit.csv.
5. Section 05 identifies the three busiest months and measures annual growth.
6. Section 06 evaluates annual forecasts. The last test in forecast.csv uses 1960 observations. Error equals forecast minus actual. Negative errors indicate underestimates.

## Data

[AirPassengers documentation](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/AirPassengers.html) credits Box, Jenkins and Reinsel (1994). [CSV mirror](https://raw.githubusercontent.com/vincentarelbundock/Rdatasets/master/csv/datasets/AirPassengers.csv) supplies raw.csv. The rownames field is an index, time is a fractional year and value is monthly international passengers in thousands. Dates cover January 1949 through December 1960. All passenger columns in the CSV outputs retain the original units. These totals cannot determine profitability or demand on a specific route.
