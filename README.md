# How does campaign conversion vary by contact type?

Public Benchmark Case Study

## Dataset and licence

[UCI Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing). Attribution: S. Moro, P. Cortez and P. Rita, UCI Machine Learning Repository. Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). This analysis groups campaign observations and calculates subscription rates.

Download [bank+marketing.zip](https://archive.ics.uci.edu/static/public/222/bank+marketing.zip), open the nested `bank.zip`, and extract `bank-full.csv` into `data/raw/`.

## Analysis

Pool all months by last recorded contact type. Each bar divides the number of subscriptions by the number of observations for that type, including the unknown category. Group denominators reflect the volume of records in each month. Differences in customer mix and targeting can affect the observed rates.

## Run

From `campaign-conversion`, run `py -3 analysis.py` with Python 3.10 or later. A successful run writes `website/src/data/case-studies/campaign-conversion.json`.
