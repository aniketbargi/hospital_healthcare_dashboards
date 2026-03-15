# Healthcare Operations Dashboard

Operational analytics focusing on utilization, SLA rate, and wait times.

## Steps
```bash
python src/etl/prepare_ops.py
```

Import `data/processed/ops_clean.csv` into Power BI and create visuals for:
- Utilization trend
- SLA met rate
- Average wait time
- Patients served by modality

