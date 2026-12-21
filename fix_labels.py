import csv, io, sys

labels = {
    'L01': 'NOT_SUPPORTED', 'L02': 'NOT_SUPPORTED', 'L03': 'SUPPORTED',
    'L04': 'NOT_SUPPORTED', 'L05': 'NOT_SUPPORTED', 'L06': 'SUPPORTED',
    'L07': 'SUPPORTED',     'L08': 'SUPPORTED',     'L09': 'SUPPORTED',
    'L10': 'NOT_SUPPORTED', 'L11': 'SUPPORTED',     'L12': 'SUPPORTED',
    'L13': 'NOT_SUPPORTED', 'L14': 'SUPPORTED',     'L15': 'SUPPORTED',
    'L16': 'SUPPORTED',     'L17': 'NOT_SUPPORTED', 'L18': 'NOT_SUPPORTED',
    'L19': 'SUPPORTED',     'L20': 'SUPPORTED',     'L21': 'NOT_SUPPORTED',
    'L22': 'SUPPORTED',     'L23': 'NOT_SUPPORTED', 'L24': 'SUPPORTED',
    'L25': 'NOT_SUPPORTED', 'L26': 'SUPPORTED',     'L27': 'SUPPORTED',
    'L28': 'NOT_SUPPORTED', 'L29': 'NOT_SUPPORTED', 'L30': 'NOT_SUPPORTED',
}

data = open('evals/labels.csv', 'rb').read().decode('utf-8-sig')
reader = csv.DictReader(io.StringIO(data))
fieldnames = reader.fieldnames
rows = []
for row in reader:
    row['human_label'] = labels.get(row['id'], row.get('human_label', ''))
    rows.append(row)

buf = io.StringIO()
writer = csv.DictWriter(buf, fieldnames=fieldnames)
writer.writeheader()
writer.writerows(rows)

open('evals/labels.csv', 'wb').write(('\ufeff' + buf.getvalue()).encode('utf-8'))
print(f"Done: {len(rows)} rows, {sum(1 for r in rows if r['human_label']) } labeled")
