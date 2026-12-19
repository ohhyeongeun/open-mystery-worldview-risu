# Open Mystery Worldview — RisuAI Edition

> **창작 허구 안내 / Creative Fiction Notice:** 이 저장소의 모든 세계관 설정, 인물, 사건, 연대기, 세력 및 로어북 항목은 **인터랙티브 롤플레잉(RisuAI)과 공동 창작을 위한 순수 허구(Creative Fiction)**입니다. 실제 역사적·과학적·의학적 사실이나 실존 인물·단체와 무관하며, 원본 Notion 아카이브에 섞여 있던 원시 채팅 로그·타임스탬프·개인적 잡담·비공개 발언은 모두 제거되었습니다.
>
> All lore, characters, timelines, factions, and lorebook entries in this repository are **pure creative fiction** built for interactive roleplay in **RisuAI** and open-source collaborative storytelling. They are not objective real-world claims. Raw chat timestamps, personal banter, and corrupted media references from the original Notion export have been scrubbed.

## Repository Structure / 저장소 구조

- `risuai/lorebook.json` — RisuAI / Character Card v2-compatible lorebook (`keys`, `comment`, `content`, `insertion_order`, `enabled`, plus standard CCv2 fields).
- `risuai/character_starter.json` — Clean starter Character Card v2 (CCv2) template ready to import into RisuAI as a World Narrator / GM card.
- `worldbuilding/` — Cleaned Markdown canon documents separated by era, faction, character, and speculative concept:
  - `worldbuilding/eras/` — `ancient.md` (고대), `near-future.md` (근미래), `deep-future.md` (미래)
  - `worldbuilding/factions/` — `locations-and-factions.md` (툼루미아, 붉은 숲, 라이다이, 범아시아 경제협력체 등)
  - `worldbuilding/characters/` — `isekai-cast.md` (이안, 베른, 리슈머, 이사도라, 이사야, 레아, 데스먼 등)
  - `worldbuilding/concepts/` — `worldview-systems.md` (마법-과학 동일론, 이어웜 검열 사고, 2123 AI 윤리법, 신호 평가 척도)
- `scripts/validate_lorebook.py` — Schema, completeness, and PII/timestamp hygiene validator.
- `tests/test_lorebook.py` — Automated `pytest` suite verifying lorebook integrity and scrubbing rules.
- `LICENSE` — Dual license (`CC-BY-SA-4.0` for creative lore & JSON data, `MIT` for scripts & tests).

## How to Import into RisuAI / RisuAI 적용 방법

### 한국어 가이드
1. **캐릭터 카드 불러오기**: RisuAI에서 **캐릭터 추가 → 파일에서 불러오기(Import)**를 선택한 뒤 `risuai/character_starter.json`을 업로드합니다.
2. **로어북 불러오기**: 불러온 캐릭터의 **로어북(Lorebook) → 가져오기(Import)**에서 `risuai/lorebook.json`을 선택합니다.
   - 또는 **글로벌 로어북**으로 등록하여 여러 캐릭터와 공유할 수도 있습니다.
3. **시나리오 전환**: 스타터 카드는 **고대 신화 / 이세계 판타지(툼루미아·붉은 숲)**와 **근미래·먼 미래 SF(라이다이·포스트휴머니즘)**를 모두 지원하는 **세계관 내레이터(World Narrator)** 템플릿입니다. 첫 메시지나 대화 시작 시 원하는 시대를 지정하면 해당 키워드 항목만 자동으로 활성화됩니다.

### English Guide
1. **Import Starter Character**: In RisuAI, go to **Add Character → Import** and upload `risuai/character_starter.json`.
2. **Import Lorebook**: Open the character's **Lorebook → Import** tab and select `risuai/lorebook.json` (or import it as a global lorebook to share across multiple characters).
3. **Choose Your Era**: The starter card acts as a neutral World Narrator supporting both the *Isekai / Ancient Myth* track and the *Near-Future / Deep-Future Sci-Fi* track. Mentioning era or faction keywords automatically triggers the corresponding lorebook entries.

## Canon vs. Raw Archive Hygiene / 정본과 원본 아카이브 구분

- **Included (Cleaned Creative Canon):** Era timelines (`고대`, `근미래`, `미래`), locations and factions (`툼루미아`, `붉은 숲`, `라이다이`, `범아시아 경제협력체`), character sketches (`이안`, `베른`, `리슈머`, `이사도라`, `이사야`, `레아`, `데스먼`, `처용`, `루시퍼`, `마고`), and fictionalized worldbuilding systems.
- **Excluded (Scrubbed):** Raw KakaoTalk timestamps/handles, personal life remarks, unrelated tarot/suicide banter, explicit slurs, unverified real-world conspiracy claims, and references to 2 corrupted PNG files from the source archive (`Untitled 2.png`, `Untitled 3.png`).

## Validation / 검증 실행

```bash
python3 scripts/validate_lorebook.py
pytest -v
```

## License / 라이선스

- Creative worldbuilding documents (`worldbuilding/`, `risuai/`, `README.md`): **CC-BY-SA-4.0**
- Validation scripts and tests (`scripts/`, `tests/`): **MIT**

## RisuRealm Listing & Sync / RisuRealm 연동 및 동기화

- **Live RisuRealm Card:** [https://realm.risuai.net/character/47d06801-71f0-4473-9dc5-4c30ad75ece0](https://realm.risuai.net/character/47d06801-71f0-4473-9dc5-4c30ad75ece0)
- **Target Platform:** [RisuRealm (`realm.risuai.net`)](https://realm.risuai.net)
- **Current Version:** `0.1.0` (synced with `risuai/character_starter.json` → `data.character_version`)
- **Direct Raw Lorebook URL:** [https://raw.githubusercontent.com/ohhyeongeun/open-mystery-worldview-risu/main/risuai/lorebook.json](https://raw.githubusercontent.com/ohhyeongeun/open-mystery-worldview-risu/main/risuai/lorebook.json)
- **Issues / Feedback:** [https://github.com/ohhyeongeun/open-mystery-worldview-risu/issues](https://github.com/ohhyeongeun/open-mystery-worldview-risu/issues)
- **Pull Requests:** [https://github.com/ohhyeongeun/open-mystery-worldview-risu/pulls](https://github.com/ohhyeongeun/open-mystery-worldview-risu/pulls)
- **Upload Guide:** See [`RISUREALM_UPLOAD_GUIDE.md`](RISUREALM_UPLOAD_GUIDE.md) for Korean title, summary, recommended tags, content notice, and SemVer version-bump workflow.
- **Listing Status:** `synced` (live on RisuRealm: [https://realm.risuai.net/character/47d06801-71f0-4473-9dc5-4c30ad75ece0](https://realm.risuai.net/character/47d06801-71f0-4473-9dc5-4c30ad75ece0))
