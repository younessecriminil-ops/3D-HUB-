import pandas as pd
import json
from pathlib import Path

BASE = Path(__file__).resolve().parents[2]
RAW = BASE / '..' / 'sample_data' / 'sample_ticks.csv'
OUT = BASE / '..' / 'sample_data' / 'sample_ticks.jsonl'


def normalize():
    df = pd.read_csv(RAW)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    df['price'] = df['price'].astype(float)
    df['volume'] = df['volume'].astype(float)

    with OUT.open('w', encoding='utf-8') as f:
        for _, row in df.iterrows():
            obj = {
                'timestamp': row['timestamp'].isoformat(),
                'price': row['price'],
                'volume': row['volume'],
                'side': row.get('side', 'unknown'),
                'order_id': row.get('order_id')
            }
            f.write(json.dumps(obj) + '\n')


if __name__ == '__main__':
    normalize()
    print(f'Wrote normalized data to {OUT}')
