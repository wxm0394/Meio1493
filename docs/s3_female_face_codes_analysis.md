# S3 Female Face Codes Morph-Key Decode & Distribution Report

## 1. Overview
- **Female troops/heroes**: 357
- **Valid non-zero face codes**: 600
- **Face codes with extreme morph values**: 447

## 2. 28 Morph-Key Value Distribution

| Key # | Morph Key Name | 0 (Min) | 1 | 2 | 3 (Neutral) | 4 | 5 | 6 | 7 (Max) | Mean | Extreme Rate (0 or 7) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | `Chin_Forward` | 369 | 18 | 25 | 69 | 24 | 30 | 8 | 57 | 1.61 | 71.0% |
| 1 | `Jaw_Width` | 369 | 30 | 26 | 58 | 24 | 25 | 6 | 62 | 1.58 | 71.8% |
| 2 | `Mouth_Width` | 372 | 19 | 7 | 51 | 40 | 25 | 29 | 57 | 1.74 | 71.5% |
| 3 | `Jaw_Position` | 367 | 28 | 17 | 55 | 27 | 32 | 66 | 8 | 1.58 | 62.5% |
| 4 | `Cheeks` | 370 | 33 | 18 | 63 | 19 | 28 | 64 | 5 | 1.49 | 62.5% |
| 5 | `Nose_Height` | 366 | 31 | 19 | 54 | 39 | 30 | 58 | 3 | 1.51 | 61.5% |
| 6 | `Nose_Width` | 372 | 10 | 44 | 66 | 22 | 23 | 9 | 54 | 1.55 | 71.0% |
| 7 | `Nose_Size` | 375 | 39 | 8 | 51 | 20 | 37 | 8 | 62 | 1.59 | 72.8% |
| 8 | `Nose_Bridge` | 373 | 20 | 23 | 47 | 41 | 15 | 27 | 54 | 1.64 | 71.2% |
| 9 | `Cheek_Bones` | 373 | 35 | 24 | 55 | 19 | 72 | 22 | 0 | 1.36 | 62.2% |
| 10 | `Eye_to_Eye_Dist` | 377 | 38 | 26 | 58 | 13 | 12 | 19 | 57 | 1.48 | 72.3% |
| 11 | `Eye_Shape` | 378 | 33 | 12 | 69 | 17 | 8 | 22 | 61 | 1.55 | 73.2% |
| 12 | `Eye_Depth` | 375 | 32 | 12 | 47 | 30 | 31 | 14 | 59 | 1.61 | 72.3% |
| 13 | `Eyelids` | 375 | 13 | 32 | 62 | 18 | 19 | 27 | 54 | 1.62 | 71.5% |
| 14 | `Eye_Width` | 375 | 27 | 14 | 55 | 23 | 31 | 72 | 3 | 1.53 | 63.0% |
| 15 | `Eyebrow_Position` | 375 | 31 | 9 | 53 | 19 | 17 | 42 | 54 | 1.67 | 71.5% |
| 16 | `Eyebrow_Height` | 376 | 21 | 16 | 57 | 37 | 21 | 18 | 54 | 1.60 | 71.7% |
| 17 | `Eyebrow_Shape` | 373 | 36 | 18 | 50 | 39 | 14 | 70 | 0 | 1.45 | 62.2% |
| 18 | `Face_Width` | 378 | 28 | 21 | 60 | 14 | 15 | 25 | 59 | 1.57 | 72.8% |
| 19 | `Face_Depth` | 380 | 28 | 13 | 62 | 33 | 7 | 23 | 54 | 1.54 | 72.3% |
| 20 | `Face_Ratio` | 378 | 43 | 19 | 50 | 25 | 10 | 15 | 60 | 1.49 | 73.0% |
| 21 | `Chin_Shape` | 384 | 42 | 11 | 52 | 27 | 27 | 3 | 54 | 1.43 | 73.0% |
| 22 | `Chin_Size` | 374 | 40 | 18 | 53 | 36 | 20 | 2 | 57 | 1.48 | 71.8% |
| 23 | `Nose_Shape` | 374 | 5 | 55 | 66 | 25 | 5 | 70 | 0 | 1.43 | 62.3% |
| 24 | `Eyebrow_Depth` | 374 | 46 | 13 | 67 | 31 | 4 | 60 | 5 | 1.35 | 63.2% |
| 25 | `Temple_Width` | 379 | 32 | 15 | 63 | 31 | 18 | 59 | 3 | 1.40 | 63.7% |
| 26 | `Mouth-Nose_Distance` | 373 | 42 | 28 | 58 | 23 | 21 | 54 | 1 | 1.33 | 62.3% |
| 27 | `Post-Edit` | 319 | 0 | 4 | 30 | 0 | 0 | 0 | 247 | 3.04 | 94.3% |

## 3. Root Cause of Distortion under 28-Key Scheme
Base female face codes originally used 21-key (FCO) or 4-key (Native) layouts. Unused high bits (mostly 0 or 7) map directly onto critical features under the 28-key layout (`Mouth-Nose_Distance`, `Chin_Size`, `Face_Ratio`, `Eye_Depth`), producing extreme distortion.

## 4. Proposed Fixes (Plan Only)
- **Option A (Recommended)**: clamp every key to safe neutral range `[2, 5]` (preserves individual variation while removing 0/1/6/7 extremes).
- **Option B**: reset all 28 keys to neutral `3` (`0b011`) — zero distortion, uniform head silhouette.
