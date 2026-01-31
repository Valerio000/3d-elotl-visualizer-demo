#!/usr/bin/env python3
"""
Seed Axolotl Scene Data
=======================

Purpose:
  Sample 3-5 representative Nahuatl-Spanish sentence pairs from the Axolotl corpus
  (via py-elotl) and populate data/scene-mock.json with ScenePoint objects.

How to run:
  From the project root:
    python scripts/seed_axolotl_scene.py

Requirements:
  - Python 3.8+
  - elotl package (will attempt auto-install if missing)

What it does:
  1. Loads the Axolotl corpus using py-elotl
  2. Samples sentences with 5-25 tokens in Nahuatl
  3. Prefers diversity: at least 2 sources, 2 dialects
  4. Generates deterministic random 3D positions (seed=42)
  5. Writes valid JSON array to data/scene-mock.json

Note:
  Running multiple times produces identical output (idempotent).
"""

import json
import os
import sys
import random
from pathlib import Path

# Ensure elotl is available
try:
    import elotl.corpus
except ImportError:
    print("Installing elotl package...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "elotl", "--quiet"])
    import elotl.corpus

# Configuration
RANDOM_SEED = 42
TARGET_COUNT = 5
MIN_TOKENS = 5
MAX_TOKENS = 25
PROJECT_ROOT = Path(__file__).parent.parent
OUTPUT_FILE = PROJECT_ROOT / "data" / "scene-mock.json"


def count_tokens(text: str) -> int:
    """Simple whitespace-based token count."""
    return len(text.split())


def load_axolotl_corpus():
    """
    Load Axolotl corpus and return list of entries.
    Each entry is a list: [spanish, nahuatl, language_name, document, dialect_code]
    """
    print("Loading Axolotl corpus...")
    
    # Discover available corpora
    available = elotl.corpus.list_of_corpus()
    print(f"Available corpora: {[c[0] for c in available]}")
    
    # Load Axolotl specifically
    axolotl = elotl.corpus.load('axolotl')
    
    print(f"Loaded {len(axolotl)} entries from Axolotl corpus")
    return axolotl


def inspect_entry_structure(entry):
    """
    Programmatically discover the field structure in an Axolotl entry.
    Axolotl entries are lists with positional fields.
    """
    print(f"\nInspecting entry structure:")
    print(f"Entry type: {type(entry)}")
    print(f"Entry length: {len(entry)}")
    
    if isinstance(entry, list):
        print(f"\nSample entry (list with {len(entry)} elements):")
        field_names = ['spanish', 'nahuatl', 'language_name', 'document', 'dialect_code']
        for i, (value, name) in enumerate(zip(entry, field_names)):
            if isinstance(value, str) and len(value) > 80:
                print(f"  [{i}] {name}: {value[:80]}...")
            else:
                print(f"  [{i}] {name}: {value}")
    
    return entry


def extract_sentence_data(entry):
    """
    Extract relevant fields from an entry.
    Entry format: [spanish, nahuatl, language_name, document, dialect_code]
    Returns dict with: nahuatl, spanish, dialect, source
    """
    if not isinstance(entry, list) or len(entry) < 5:
        return None
    
    spanish = entry[0].strip() if entry[0] else ""
    nahuatl = entry[1].strip() if entry[1] else ""
    language_name = entry[2].strip() if entry[2] else "Nahuatl"
    document = entry[3].strip() if entry[3] else "unknown"
    dialect_code = entry[4].strip() if entry[4] else "unknown"
    
    # Skip if missing essential fields
    if not spanish or not nahuatl:
        return None
    
    return {
        'nahuatl': nahuatl,
        'spanish': spanish,
        'dialect': dialect_code,
        'source': document,
        'language_name': language_name
    }


def sample_sentences(corpus, target_count=TARGET_COUNT):
    """
    Sample representative sentences from corpus based on criteria:
    - Sentence length 5-25 tokens
    - Diversity in sources and dialects
    """
    print(f"\nSampling {target_count} representative sentences...")
    
    # First, inspect one entry to understand structure
    if len(corpus) > 0:
        inspect_entry_structure(corpus[0])
    
    # Collect candidates
    candidates = []
    sources_seen = set()
    dialects_seen = set()
    
    for idx, entry in enumerate(corpus):
        data = extract_sentence_data(entry)
        
        # Skip if extraction failed or missing essential fields
        if data is None:
            continue
        
        # Check token count
        token_count = count_tokens(data['nahuatl'])
        if token_count < MIN_TOKENS or token_count > MAX_TOKENS:
            continue
        
        # Track diversity
        source = data['source']
        dialect = data['dialect']
        
        # Add to candidates
        candidates.append({
            'data': data,
            'tokens': token_count,
            'source': source,
            'dialect': dialect,
            'is_new_source': source not in sources_seen,
            'is_new_dialect': dialect not in dialects_seen
        })
        
        sources_seen.add(source)
        dialects_seen.add(dialect)
        
        # Stop early if we have enough good candidates
        if len(candidates) >= target_count * 10:
            break
    
    print(f"Found {len(candidates)} valid candidates")
    print(f"Sources available: {sources_seen}")
    print(f"Dialects available: {dialects_seen}")
    
    # Select final sample with diversity preference
    selected = []
    selected_sources = set()
    selected_dialects = set()
    
    # First pass: prioritize new sources and dialects
    for candidate in candidates:
        if len(selected) >= target_count:
            break
        
        # Prefer entries that add diversity
        adds_source = candidate['source'] not in selected_sources
        adds_dialect = candidate['dialect'] not in selected_dialects
        
        if adds_source or adds_dialect or len(selected) < 2:
            selected.append(candidate['data'])
            selected_sources.add(candidate['source'])
            selected_dialects.add(candidate['dialect'])
    
    # If we need more, add any valid candidates
    if len(selected) < target_count:
        for candidate in candidates:
            if len(selected) >= target_count:
                break
            if candidate['data'] not in selected:
                selected.append(candidate['data'])
    
    print(f"\nSelected {len(selected)} sentences:")
    print(f"  Sources: {selected_sources}")
    print(f"  Dialects: {selected_dialects}")
    
    return selected


def generate_position(index: int, seed: int = RANDOM_SEED):
    """
    Generate deterministic random 3D position for given index.
    Uses seeded PRNG so output is reproducible.
    """
    rng = random.Random(seed + index)
    return {
        'x': round(rng.uniform(-1.0, 1.0), 2),
        'y': round(rng.uniform(-1.0, 1.0), 2),
        'z': round(rng.uniform(-1.0, 1.0), 2)
    }


def create_scene_points(sentences):
    """
    Convert sampled sentences to ScenePoint format.
    """
    scene_points = []
    
    for idx, sent in enumerate(sentences, start=1):
        point = {
            'id': f"axolotl-{idx:04d}",
            'text_indigenous': sent['nahuatl'],
            'text_spanish': sent['spanish'],
            'language': 'nahuatl',
            'dialect': sent['dialect'],
            'source': f"Axolotl / {sent['source']}",
            'position': generate_position(idx)
        }
        scene_points.append(point)
    
    return scene_points


def write_scene_data(scene_points, output_file):
    """
    Write scene points to JSON file.
    """
    print(f"\nWriting {len(scene_points)} scene points to {output_file}")
    
    # Ensure parent directory exists
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    # Write pretty-printed JSON
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(scene_points, f, ensure_ascii=False, indent=2)
    
    print(f"✓ Successfully wrote {output_file}")


def main():
    """Main execution."""
    print("=" * 60)
    print("Seeding Axolotl Scene Data")
    print("=" * 60)
    
    # Load corpus
    corpus = load_axolotl_corpus()
    
    if len(corpus) == 0:
        print("ERROR: No entries found in Axolotl corpus")
        sys.exit(1)
    
    # Sample sentences
    sentences = sample_sentences(corpus, TARGET_COUNT)
    
    if len(sentences) == 0:
        print("ERROR: Could not find any valid sentences matching criteria")
        sys.exit(1)
    
    # Create scene points
    scene_points = create_scene_points(sentences)
    
    # Write to file
    write_scene_data(scene_points, OUTPUT_FILE)
    
    # Show redacted example
    print("\n" + "=" * 60)
    print("Example ScenePoint (redacted):")
    print("=" * 60)
    example = {
        'id': scene_points[0]['id'],
        'text_indigenous': '<NAHUATL_SENTENCE>',
        'text_spanish': '<SPANISH_SENTENCE>',
        'language': scene_points[0]['language'],
        'dialect': scene_points[0]['dialect'],
        'source': scene_points[0]['source'],
        'position': scene_points[0]['position']
    }
    print(json.dumps(example, indent=2, ensure_ascii=False))
    
    print("\n✓ Done! Scene data is ready.")
    print(f"  Run your Next.js app to see {len(scene_points)} Axolotl sentences.")


if __name__ == '__main__':
    main()
