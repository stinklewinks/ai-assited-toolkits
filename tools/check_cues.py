import csv, sys
from pathlib import Path

def validate(path):
    with Path(path).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f, strict=True)
        if reader.fieldnames != 'id trigger owner action ack fallback'.split():
            raise ValueError('Use templates/cues.csv headers')
        cues = {}
        for i, row in enumerate(reader, 2):
            if None in row or not all(v and v.strip() for v in row.values()):
                raise ValueError(f'Incomplete or extra field at row {i}')
            key = row['id'].strip()
            if key in cues or key == 'STOP':
                raise ValueError(f'Duplicate or reserved ID {key}')
            cues[key] = row['fallback'].strip()
    if 'HOLD' not in cues or 'END' not in cues or cues['END'] != 'STOP':
        raise ValueError('Require HOLD and END with END leading to STOP')
    for key in cues:
        seen = set()
        node = key
        while node != 'STOP':
            if node in seen or node not in cues:
                raise ValueError(f'Broken or cyclic fallback from {key} at {node}')
            seen.add(node)
            node = cues[node]
        if 'END' not in seen:
            raise ValueError(f'{key} bypasses END')
    return len(cues)

if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit('Usage: python tools/check_cues.py path/to/cues.csv')
    try:
        print(f'{validate(sys.argv[1])} cues validated for structure and fallback chains only')
    except (ValueError, OSError, csv.Error) as e:
        sys.exit(str(e))
