import pandas as pd
from pathlib import Path

RAW = Path('data/raw/ops.csv')
OUT = Path('data/processed/ops_clean.csv')

Path('data/processed').mkdir(parents=True, exist_ok=True)

def main():
    df = pd.read_csv(RAW, parse_dates=['date'])
    df['sla_rate'] = df['sla_met_count'] / df['patients_served'].clip(lower=1)
    df.to_csv(OUT, index=False)
    print('Saved:', OUT)

if __name__ == '__main__':
    main()
