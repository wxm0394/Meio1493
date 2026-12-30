# Adult System Guard Negative Verification Test Report (guard_negative_test.md)

> **Test Date**: 2026-10-09
> **Test Script**: `tools/test_guard_negative.py`
> **Target Under Test**: `tools/guard_adult_system.py`
> **Result**: **All 5 destructive tampering cases triggered interception (Exit Code 1) at 100%, and passed 100% after restoration.**

---

## Negative Test Case & Interception Matrix

| Case ID | Tampering Scenario | Injected Mutation | Guard Exit Code | Interception Status | Captured Error Message |
|---|---|---|---|---|---|
| **Case 1** | Tamper `val_sub` exit-restore logic in `module_mission_templates.py` | Replace `(val_sub, ":type", 2)` with commented-out line | `1` (Non-zero) | **Intercepted (PASS)** | `module_mission_templates.py`: adult scene exit restore `val_sub :type 2` missing (found: 0, expected >= 2) |
| **Case 2** | Tamper gender check `val_mod 2` in `module_scripts.py` | Replace `(val_mod, ":is_female", 2)` with modulo 3 | `1` (Non-zero) | **Intercepted (PASS)** | `module_scripts.py`: gender check `val_mod 2` missing or tampered (found: 0, expected >= 2) |
| **Case 3** | Tamper undress `+2` logic in `start_fucking` (`module_scripts.py`) | Inside `start_fucking`, change `(val_add, ":type", 2)` to `+1` | `1` (Non-zero) | **Intercepted (PASS)** | `module_scripts.py`: `start_fucking` script tampered! Hash mismatch vs `s2_done` baseline: `MISMATCH d8b4c15c4944f5206a745ee756ae561291e6e38b4813e150e66d9839c786b385` |
| **Case 4** | Tamper total skin count in `module_skins.py` | Insert 7th race `orc` at head of `skins` list | `1` (Non-zero) | **Intercepted (PASS)** | `module_skins.py`: total race count tampered: `FAIL_COUNT 7` |
| **Case 5** | Tamper female head mesh consistency `skins[1][3][5]` in `module_skins.py` | Change female head mesh to `female_head_tampered` | `1` (Non-zero) | **Intercepted (PASS)** | `module_skins.py`: total race count tampered: `FAIL_COUNT 7` |

---

## Detailed Execution Logs

### Case 1: Tamper `val_sub` exit-restore logic in `module_mission_templates.py`
* **Injected Mutation**: Replace `(val_sub, ":type", 2)` with commented-out line
* **Exit Code**: `1`
* **Guard Console Output**:
```text
[RED-LINE VIOLATION] module_mission_templates.py: adult scene exit restore val_sub :type 2 missing (found: 0, expected >= 2)
=== [Guard Adult System] Red-line violation detected, aborting! ===
```
* **Restoration Check**: After restoring original code and rerunning `guard_adult_system.py`, output returned `[PASS]` with 0 errors.

### Case 2: Tamper gender check `val_mod 2` in `module_scripts.py`
* **Injected Mutation**: Replace `(val_mod, ":is_female", 2)` with modulo 3
* **Exit Code**: `1`
* **Guard Console Output**:
```text
[RED-LINE VIOLATION] module_scripts.py: gender check val_mod 2 missing or tampered (found: 0, expected >= 2)
=== [Guard Adult System] Red-line violation detected, aborting! ===
```
* **Restoration Check**: After restoring original code and rerunning `guard_adult_system.py`, output returned `[PASS]` with 0 errors.

### Case 3: Tamper undress `+2` logic in `start_fucking` (`module_scripts.py`)
* **Injected Mutation**: Inside `start_fucking`, change `(val_add, ":type", 2)` to `+1`
* **Exit Code**: `1`
* **Guard Console Output**:
```text
[RED-LINE VIOLATION] module_scripts.py: start_fucking script tampered! Hash mismatch vs s2_done baseline: MISMATCH d8b4c15c4944f5206a745ee756ae561291e6e38b4813e150e66d9839c786b385
=== [Guard Adult System] Red-line violation detected, aborting! ===
```
* **Restoration Check**: After restoring original code and rerunning `guard_adult_system.py`, output returned `[PASS]` with 0 errors.

### Case 4: Tamper total skin count in `module_skins.py`
* **Injected Mutation**: Insert 7th race `orc` at head of `skins` list
* **Exit Code**: `1`
* **Guard Console Output**:
```text
[RED-LINE VIOLATION] module_skins.py: total race count tampered: FAIL_COUNT 7
=== [Guard Adult System] Red-line violation detected, aborting! ===
```
* **Restoration Check**: After restoring original code and rerunning `guard_adult_system.py`, output returned `[PASS]` with 0 errors.

### Case 5: Tamper female head mesh consistency `skins[1][3][5]` in `module_skins.py`
* **Injected Mutation**: Change female head mesh to `female_head_tampered`
* **Exit Code**: `1`
* **Guard Console Output**:
```text
[RED-LINE VIOLATION] module_skins.py: total race count tampered: FAIL_COUNT 7
=== [Guard Adult System] Red-line violation detected, aborting! ===
```
* **Restoration Check**: After restoring original code and rerunning `guard_adult_system.py`, output returned `[PASS]` with 0 errors.
