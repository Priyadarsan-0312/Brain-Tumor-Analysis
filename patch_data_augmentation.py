import json

path = 'Data Augmentation.ipynb'
with open(path, 'r', encoding='utf-8') as f:
    nb = json.load(f)
changed = False
for cell in nb.get('cells', []):
    if cell.get('cell_type') == 'code':
        src = ''.join(cell.get('source', []))
        if 'augment_data(file_dir=yes_path' in src and "augmented_data_path = 'augmented data/'" in src:
            src = src.replace("augmented_data_path = 'augmented data/'\n", "augmented_data_path = 'augmented data/'\nyes_path = 'yes'\nno_path = 'no'\n")
            cell['source'] = [src]
            changed = True
if changed:
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=1)
    print('patched')
else:
    print('no changes')
