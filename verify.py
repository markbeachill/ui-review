"""Verify each gallery manifest before tagging a site release."""
from pathlib import Path
from hashlib import sha256
import json

for name in ('writing-doctor', 'tutor', 'reflective', 'sports-reporter'):
    folder = Path('ui-review') / name
    manifest = json.loads((folder/'gallery-files.json').read_bytes())
    files = manifest['files']
    if manifest['product'] != name or not {'index.html', 'screens.txt'} <= set(files):
        raise ValueError(name)
    if set(files) | {'gallery-files.json'} != {p.name for p in folder.iterdir()}:
        raise ValueError('Unexpected file in '+name)
    for path, digest in files.items():
        if sha256((folder/path).read_bytes()).hexdigest() != digest:
            raise ValueError(path)
    print(name, sum(p.endswith('.png') for p in files), 'screenshots verified')
