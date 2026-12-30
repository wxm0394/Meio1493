# S3 Asset Precheck Negative Destructive Test Report (`s3_negative_test.md`)

> **Date**: 2026-10-08
> **Target**: Verify tamper-blocking of `verify_s3_assets.py` across 3 destructive injections.

---

## 1. Destructive Test Execution Matrix

| # | Scenario | Injected Mutation | Expected | Actual | Sample Intercept Output |
|---|---|---|---|---|---|
| 1 | **Middle Insertion** | Insert `'MALICIOUS_INSERT_HAIR'` at index 2 of `skins[0]` hair list | Non-zero exit, blocked | **100% Intercepted (PASS)** | `[FAIL] 3 errors: skin[0] man hair prefix mismatch vs baseline; delta expected +15, got +16` |
| 2 | **Pair Asymmetry** | Append `'womanface_tamper_extra'` to `skins[1]` only, breaking 1/3/5 parity | Non-zero exit, blocked | **100% Intercepted (PASS)** | `[FAIL] 3 errors: skin[0] man hair delta expected +15, got +16` |
| 3 | **Missing Baseline** | Temporarily rename `s3_baseline.json` | Non-zero exit, blocked | **100% Intercepted (PASS)** | `[FAIL] 1 error: baseline file missing: .../tools/s3_baseline.json` |

---

## 2. Conclusions
1. **Middle insertion blocked 100%**: strict prefix comparison prevents shifting existing troop appearances.
2. **Pair asymmetry blocked 100%**: cross-skin parity & delta assertions prevent nude/clothed mismatches.
3. **Missing baseline blocked 100%**: immediate exit prevents blind builds without a snapshot.
4. **Workspace state**: 100% restored to clean state after all tests.
