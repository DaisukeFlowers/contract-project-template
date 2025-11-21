#!/usr/bin/env python3
"""Simple metadata validator for a contract project template."""
import json
import os
import sys
from glob import glob
try:
    import yaml
    from jsonschema import validate, ValidationError
except Exception:
    print("Install requirements: pip install -r requirements.txt", file=sys.stderr)
    raise

def load_schema(path):
    with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)

def load_yaml(path):
    with open(path, 'r', encoding='utf-8') as f:
        return yaml.safe_load(f)

def find_metadata(root):
    p = os.path.join(root, 'metadata.yaml')
    if os.path.isfile(p):
        return p
    return None

def main():
    root = '.'
    schema = load_schema('metadata/schema.json')
    m = find_metadata(root)
    if not m:
        print('No metadata.yaml found in project root')
        sys.exit(2)
    data = load_yaml(m)
    try:
        validate(instance=data, schema=schema)
        print('OK:', m)
        sys.exit(0)
    except ValidationError as e:
        print('FAIL:', m)
        print(e)
        sys.exit(3)

if __name__ == '__main__':
    main()
