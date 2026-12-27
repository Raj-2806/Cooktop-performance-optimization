# Cooktop Monitoring

Finds unusual cooktop readings (overheating, gas leak, power spike) using machine learning.

The data is **simulated**. No real cooktop or sensor is connected.

## How it works
1. Create 600 minutes of power, temperature and gas readings with a few faults added
2. An Isolation Forest marks unusual readings
3. Calculate energy used
4. Save the results to `results.csv` and a chart to `chart.png`

## Tech stack
Python, Pandas, NumPy, scikit-learn, Matplotlib

## Run
On Windows, double-click `start.bat`. Or:
```bash
pip install -r requirements.txt
python main.py
```

## Limitations and next steps
- The share of unusual readings is set in advance (2.5%), so some normal readings may be flagged.
- Test with real sensor data and add live alerts.
