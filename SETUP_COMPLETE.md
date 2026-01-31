# ✅ Axolotl Scene Data Setup Complete

## What was accomplished

### 1. Created Python Seed Script
**Location:** `scripts/seed_axolotl_scene.py`

- Programmatically loads Axolotl corpus using `py-elotl` package
- Samples 5 representative Nahuatl-Spanish sentence pairs
- Applies diversity heuristics:
  - Sentence length: 5-25 tokens
  - Multiple sources (5 different historical documents)
  - Multiple dialects (nci, nhn, nhw, unknown)
- Generates deterministic 3D positions (seed=42)
- Writes valid JSON to `data/scene-mock.json`

### 2. Populated Scene Data
**Location:** `data/scene-mock.json`

Contains 5 real Axolotl entries:

1. **Classical Nahuatl (nci)** - From "Vida económica de Tenochtitlan"
2. **Classical Nahuatl (nci)** - From "Trece Poetas del Mundo Azteca"
3. **Nahuatl (nhn)** - From "El nahuatl de Tetzcoco en la actualidad"
4. **Nahuatl (unknown)** - From "Sexta Relación"
5. **Nahuatl (nhw)** - From "Lo que relatan de antes"

Each entry includes:
- Unique ID (`axolotl-0001` through `axolotl-0005`)
- Indigenous text (Nahuatl)
- Spanish translation
- Dialect code
- Source document
- 3D position (placeholder for future UMAP coordinates)

### 3. TypeScript Integration
**Location:** `lib/sceneData.ts`

- `ScenePoint` type matches JSON structure exactly
- `getSceneData()` successfully loads the 5 entries
- `getRandomNeighbor()` enables "Surprise me" functionality

### 4. Documentation
**Location:** `scripts/README.md`

Explains:
- Sampling strategy and rationale
- How to run the script
- Integration with future UMAP pipeline
- Idempotency guarantees

## Current State

✅ **Scene data populated** - 5 real Axolotl sentences loaded  
✅ **TypeScript integration working** - No linting errors  
✅ **App ready to run** - List + "Surprise me" will work immediately  

## Next Steps

### To test the app:

```bash
npm run dev
```

Then visit http://localhost:3000

**Expected behavior:**
- Left panel shows 5 Nahuatl sentences with Spanish translations
- Clicking a sentence selects it (highlights + shows in right panel)
- "Surprise me" button randomly jumps to another sentence
- All metadata (dialect, source) displays correctly

### To regenerate the data:

```bash
python scripts/seed_axolotl_scene.py
```

(Output will be identical due to deterministic sampling and seeded randomness)

### Future pipeline enhancements:

1. **Embedding generation** - Use multilingual model (LaBSE, mBERT) to embed all corpus sentences
2. **UMAP projection** - Reduce embeddings to 3D coordinates reflecting semantic similarity
3. **Real similarity search** - Replace `getRandomNeighbor()` with cosine/euclidean distance
4. **3D visualization** - Add Three.js scene with interactive point cloud
5. **Full corpus** - Scale from 5 mock entries to full 16,111 Axolotl sentences

## Sample Data Preview

**Example entry structure** (redacted for privacy):

```json
{
  "id": "axolotl-0001",
  "text_indigenous": "<NAHUATL_SENTENCE>",
  "text_spanish": "<SPANISH_SENTENCE>",
  "language": "nahuatl",
  "dialect": "nci",
  "source": "Axolotl / Vida económica de Tenochtitlan",
  "position": {
    "x": -0.92,
    "y": 0.39,
    "z": -0.71
  }
}
```

## Technical Notes

- **Corpus size:** 16,111 total Axolotl entries available
- **Data structure:** Each entry is a list `[spanish, nahuatl, language_name, document, dialect_code]`
- **Sampling:** Deterministic first-pass prioritizes diversity in sources and dialects
- **Position generation:** Seeded PRNG ensures reproducibility across runs
- **File format:** Valid JSON (no comments, trailing commas, proper UTF-8 encoding)

---

**Status:** Ready for Next.js development and manual testing ✅
