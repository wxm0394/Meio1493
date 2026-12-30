# East1135 (v1.3) License Verbatim Transcription & Compliance Audit

> **Source**: `Modules/East1135 v1.3/readme.txt`
> **Audited Assets**: `female_head_diaochan` (female head mesh), `face_01.dds`–`face_09.dds` (9 East Asian female face textures), `face_01o.dds` (aged normal map), `hair_black*.dds` (5 black hair normal maps)
> **Audit Principle**: Check strictly clause-by-clause; never infer "reuse permitted". Mark ambiguous scopes/definitions as "TBD Confirm", and record exact attribution requirements.

---

## 1. Verbatim Transcription of License & Team Notice

Preserved verbatim per D13 from `Modules/East1135 v1.3/readme.txt`:

```text
# 来自制作组的信

## 声明
《骑马与砍杀：战团》的MOD都是免费的，请勿从骗子手里购买，谨防上当受骗。

MOD可以去骑马与砍杀中文站下载站下载或者去制作组的官网或者制作组的玩家交流群免费下载。
MOD不开源，需要资源许可或者有能力的有兴趣的朋友想制作子MOD，请联系制作组QQ 410962231。
其中的OSP资源请联系原作者。

## 我们的作品
### 已发布的作品
  * 《十二世纪风云际会》
  * 《东方1135》
  * 《天命：大争之世》
### 制作中的作品
  * 《五代十国》

## 赞助我们
* 可以通过公众号文章赞赏 【石锤部落】
* 可以通过官网赞赏码赞赏 【https://shichuibuluo.com/ 】
* 可以通过爱发电主页赞赏 【https://afdian.com/a/shichui 】

## 联系我们
* 制作组官方网站: www.shichuibuluo.com
* 爱发电主页： https://afdian.com/a/shichui
* 官方微信公众号: 石锤部落
* llqs偃靖的QQ： 410962231
* llqs偃靖的Bilibili： bili_9712558177

## 石锤部落玩家QQ群
  * 1071244957
  * 772708396
  * 985291251
  * 189225102
  * 216393364
  * 431350039
  * 682399837
  * 885013073
  * 585667133
  * 1057968815
  * 1162118951
  * 726928713

########################################################

## 石锤部落子MOD授权协议  V1


子MOD必须注明是非官方版，不能沿用官方版的版本号，井且需要在MOD名称与main图片上与原版加以区分

发布时注明是 XX MOD XX 版本的子MOD

子MOD不允许引用任何未经授权的内容（包括非MOD的）

授权给子MOD的资源不允许二次授权给其它MOD

子MOD不允许移植到非PC游戏端（如手机端）

禁止将官方MOD内的任何资源用作商业用途

我们的已经发布的MOD列表：

《十二世纪风云际会》（简称《12TH》）

《东方1135》（简称《1135》）

《天命：大争之世》（简称《天命》）



遵循上述协议的情况下，可以不用知会制作组。
（当然，欢迎跟我们分享您的新MOD的消息，我们会将知会我们的子MOD在本帖内容里做个记录）



发布时间：2024.01.15

########################################################
```

*Summary English Translation*: The mod is free and closed-source; asset licenses or sub-mods require contacting QQ `410962231` (OSP assets require contacting original authors). Sub-Mod License V1 requires: (1) mark as unofficial, do not reuse official version numbers, differentiate mod name and `main` image; (2) state it is a sub-mod of XX MOD XX version; (3) no unauthorized content; (4) no sublicensing authorized assets to other mods; (5) no non-PC/mobile ports; (6) no commercial use. If all terms are followed, prior notification is optional.

---

## 2. Clause-by-Clause Compliance Analysis

### 1. Applicability & "Sub-Mod" Scope
- **Original Text Summary**: Closed-source; asset licenses/sub-mods contact QQ `410962231`; Sub-Mod License V1 applies to sub-mods of `12TH`, `1135`, or `Tianming`.
- **Meio1493 Status**: Built on Dickplomacy Reloaded / Onin no Ran rather than East1135 or 12TH. It imports only the East1135 head mesh and textures ("cross-mod single-asset borrowing", not a derivative sub-mod).
- **Verdict**: **Pending confirmation (do not assume reuse is automatically permitted)**. Before public release, contact Shichui Buluo (`QQ 410962231` / `llqs偃靖`) for explicit borrowing permission. (Note: see `docs/licenses/permission_record.md` for user's 2026-10-09 statement.)

### 2. OSP Ownership & Provenance
- **Original Text**: "Contact the original authors for OSP resources included."
- **Meio1493 Status**: `female_head_diaochan` may originate from *Fengyun Sanguo* or FCO East Asian face OSP integrated by East1135 into `meshes_face_gen2.brf`.
- **Verdict**: **Pending confirmation**. If original to Shichui Buluo, use their licensing path; if public OSP, verify original author's license on the Chinese Mount & Blade forum.

### 3. Attribution & Format Requirements
- **Mod Name & Version**: Named `Meio1493` with independent versioning — compliant.
- **Splash Image (`main.dds`)**: Uses independent Japanese ukiyo-e / Sengoku key art — compliant.
- **Required Credit Block** (for release thread & credits):
  > **Credits & Asset Attribution**:
  > Female head mesh and East Asian face texture assets originate from Shichui Buluo (*East1135* / *12TH*).
  > Official site: https://shichuibuluo.com/
  > Official WeChat: 石锤部落
  > Special thanks: Shichui Buluo team and lead `llqs偃靖`. This mod is unofficial and unaffiliated with Shichui Buluo.

### 4. Non-Commercial Use Clause
- Meio1493 is completely free, non-commercial fan work with zero paywalls, DLC bundling, or resale. **Verdict: Fully compliant.**

### 5. No Sublicensing Clause
- Meio1493 claims no original copyright on `female_head_diaochan` or accompanying textures and grants no third-party rights. **Verdict: Fully compliant.**

### 6. Platform Restriction Clause
- Targets PC *Mount & Blade: Warband* (Linux / Windows) only; no mobile port planned. **Verdict: Fully compliant.**

---

## 3. Final Audit Conclusion & Action Plan
1. **Current Dev Stage (S3)**: Internal technical verification/tuning in a **locally controlled workspace**.
2. **Before Public Release (S7/S8)**:
   - **Red-line action**: Obtain explicit written confirmation via QQ (`410962231`) or Bilibili (`bili_9712558177`) with `llqs偃靖` covering `female_head_diaochan` and the 9 face textures;
   - **Attribution**: Place the required credit block at the top of the release post and README;
   - **Fallback**: Keep a fallback plan to switch to alternative open-source OSP face meshes if cross-mod borrowing is declined.
