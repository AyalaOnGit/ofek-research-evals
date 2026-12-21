import json, sys
sys.stdout.reconfigure(encoding='utf-8')

v1 = json.loads(open('runs/prompt-v1.json', encoding='utf-8').read())
v3 = json.loads(open('runs/prompt-v3.json', encoding='utf-8').read())

# Check no_stale_source in v1
print("=== no_stale_source in v1 ===")
for item in v1['items']:
    scores = item.get('scores', {})
    if 'no_stale_source' in scores:
        print(item['id'], scores['no_stale_source'])

print("\n=== v1 item keys ===")
print(list(v1['items'][0].keys()))
print(list(v1['items'][0].get('scores', {}).keys()))

print("\n=== c03 in v3 ===")
c03 = next(i for i in v3['items'] if i['id'] == 'c03')
print('passed:', c03.get('passed'))
print('comments:', c03.get('comments'))
print('scores:', c03.get('scores'))

print("\n=== y03 in v3 ===")
y03 = next(i for i in v3['items'] if i['id'] == 'y03')
print('passed:', y03.get('passed'))
print('comments:', y03.get('comments'))
print('scores:', y03.get('scores'))
