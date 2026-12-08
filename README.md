# ECG Signal Simulator (Python + Streamlit)

A Streamlit app that loads a recorded ECG from a CSV exported from
[PhysioNet](https://physionet.org/), previews the first five samples, and plots
the signal with Matplotlib. It is the Python/Streamlit counterpart of the Delphi
`ECG-Signal-Simulator`.

## Review Video
[Watch the project review video](https://drive.google.com/file/d/16CNGThwFJH0NX9WAJzL0_UhxC0bIw9N1/view?usp=drive_link)

## Features
- Upload any PhysioNet ECG recording exported as `.csv`
- **Shows the first 5 rows** of the data before drawing the plot
- Automatic time axis: uses the `Time` column when present, otherwise builds it
  from the sampling rate (default **360 Hz** for MIT-BIH)
- Pick which signal columns to plot from a multi-select list
- Adjustable time window with a slider
- Plots each selected signal in its own Matplotlib subplot

## Data sources
- **MIT-BIH Arrhythmia Database, record 100** (`100.csv`) sampled at **360 Hz**
  with columns `sample #, MLII, V5`.
  Source: <https://physionet.org/content/mitdb/>
- **BIDMC PPG and Respiration dataset** (`bidmc_01_Signals.csv`) with columns
  `Time, RESP, PLETH, V, AVR, II` (time already in seconds).
  Source: <https://physionet.org/content/bidmc/>

A 10-second excerpt of record 100 is included in `sample_data/100.csv` so you can
try the app without downloading anything.

## Expected CSV format
MIT-BIH style (no time column, sampled at 360 Hz):
```
'sample #','MLII','V5'
0,995,1011
1,995,1011
...
```

Multiparameter style (with a `Time` column in seconds):
```
Time, RESP, PLETH, V, AVR, II
0,0.35386,0.43597,0.52549,0.30392,0.72549
...
```

The app detects the format automatically. Columns named `sample #`, `sample`,
`index`, `samples`, `Time`, or `timestamp` are treated as axes, not signals.

## Requirements
- Python 3.9+
- `streamlit`, `numpy`, `matplotlib` (see `requirements.txt`)

## Run
```
pip install -r requirements.txt
streamlit run app.py
```
Then open the URL Streamlit prints, upload a CSV file, preview the top rows, and
view the plotted signals.

## Project structure
- `app.py`: the Streamlit application
- `requirements.txt`: Python dependencies
- `sample_data/100.csv`: 10-second excerpt of MIT-BIH record 100
- `LICENSE`: MIT license

## License
Released under the [MIT License](LICENSE).
