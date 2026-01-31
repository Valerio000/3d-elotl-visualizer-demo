# Scripts Directory

## Overview

This directory contains data preparation scripts for the Elotl Semantic Explorer.

## Current Scripts

### `seed_axolotl_scene.py`

**Purpose:** Populate the initial scene data with real Nahuatl-Spanish sentence pairs from the Axolotl corpus.

**Run from project root:**
```bash
python scripts/seed_axolotl_scene.py
```

**What it does:**

1. **Loads Axolotl corpus** via the `elotl` Python package
2. **Discovers field names programmatically** (doesn't hardcode assumptions)
3. **Samples 3-5 representative sentences** using these heuristics:
   - Sentence length: 5-25 tokens (Nahuatl text)
   - Diversity: at least 2 different source documents
   - Diversity: at least 2 different dialect/variant codes (when available)
4. **Generates deterministic positions** using PRNG seed 42 (so re-runs produce identical output)
5. **Writes to `data/scene-mock.json`** in ScenePoint format

**Output format:**
```json
{
  "id": "axolotl-0001",
  "text_indigenous": "...",
  "text_spanish": "...",
  "language": "nahuatl",
  "dialect": "nci",
  "source": "Axolotl / document_name",
  "position": { "x": 0.12, "y": -0.34, "z": 0.56 }
}
```

**Sampling Strategy:**

- **Why 5-25 tokens?** Filters out fragments (too short) and very long compound sentences (too long). This range represents typical conversational sentences.
- **Why source diversity?** Shows that Axolotl aggregates multiple documents. Helps users see variation.
- **Why dialect diversity?** Nahuatl has many variants (Central/nci, Huasteca/nhe, etc.). Sampling multiple dialects demonstrates the richness of the corpus.
- **Deterministic selection:** First-pass priority to entries that add new sources/dialects, then fills remaining slots. Always uses same random seed for positions.

**Integration with the pipeline:**

- **Current (mock phase):** Positions are random 3D coordinates in [-1, 1]³
- **Future (full pipeline):**
  1. Embed all sentences using a multilingual model (e.g., LaBSE)
  2. Run UMAP dimensionality reduction on embeddings → 3D coordinates
  3. Replace random positions with UMAP outputs
  4. Similarity search will use actual embedding distance (cosine/euclidean)

**Idempotency:**

Running the script multiple times overwrites `data/scene-mock.json` with the same content (same sentences, same positions) due to deterministic sampling and seeded randomness.

---

## Dependencies

- Python 3.8+
- `elotl` package (auto-installed if missing)

## Future Scripts

Planned additions:
- `embed_sentences.py` - Generate embeddings for all corpus sentences
- `compute_umap.py` - Reduce embeddings to 3D coordinates
- `build_full_scene.py` - Create full scene data with real similarity graph
