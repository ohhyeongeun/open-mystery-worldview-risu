[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh.md)

# Open Mystery Worldview — RisuAI Edition

> **Creative Fiction Notice:** All worldbuilding settings, characters, events, timelines, factions, and lorebook entries in this repository are **pure creative fiction for interactive roleplaying (RisuAI) and collaborative storytelling**. They have nothing to do with real historical, scientific, or medical facts or with real people or organizations, and all raw chat logs, timestamps, personal banter, and private remarks that were mixed into the original Notion archive have been removed.
>
> All lore, characters, timelines, factions, and lorebook entries in this repository are **pure creative fiction** built for interactive roleplay in **RisuAI** and open-source collaborative storytelling. They are not objective real-world claims. Raw chat timestamps, personal banter, and corrupted media references from the original Notion export have been scrubbed.

## Repository Structure

- `risuai/lorebook.json` — RisuAI / Character Card v2-compatible lorebook (`keys`, `comment`, `content`, `insertion_order`, `enabled`, plus standard CCv2 fields).
- `risuai/character_starter.json` — Clean starter Character Card v2 (CCv2) template ready to import into RisuAI as a World Narrator / GM card.
- `worldbuilding/` — Cleaned Markdown canon documents separated by era, faction, character, and speculative concept:
  - `worldbuilding/eras/` — `ancient.md` (Ancient), `near-future.md` (Near Future), `deep-future.md` (Future)
  - `worldbuilding/factions/` — `locations-and-factions.md` (Tumrumia, the Red Forest, Raidai, the Pan-Asian Economic Cooperation body, etc.)
  - `worldbuilding/characters/` — `isekai-cast.md` (Ian, Bern, Rishumer, Isadora, Isaiah, Leah, Desmon, etc.)
  - `worldbuilding/concepts/` — `worldview-systems.md` (the magic–science identity theory, the earworm censorship incident, the 2123 AI Ethics Act, the signal evaluation scale)
- `scripts/validate_lorebook.py` — Schema, completeness, and PII/timestamp hygiene validator.
- `tests/test_lorebook.py` — Automated `pytest` suite verifying lorebook integrity and scrubbing rules.
- `LICENSE` — Dual license (`CC-BY-SA-4.0` for creative lore & JSON data, `MIT` for scripts & tests).

## How to Import into RisuAI

### English Guide
1. **Import the character card**: In RisuAI, select **Add Character → Import** and upload `risuai/character_starter.json`.
2. **Import the lorebook**: In the imported character's **Lorebook → Import**, select `risuai/lorebook.json`.
   - Alternatively, you can register it as a **global lorebook** to share it across multiple characters.
3. **Switch scenarios**: The starter card is a **World Narrator** template supporting both **ancient myth / isekai fantasy (Tumrumia and the Red Forest)** and **near-future / far-future SF (Raidai and posthumanism)**. If you specify the era you want in the first message or at the start of the conversation, only the corresponding keyword entries are activated automatically.

### English Guide (summary)
1. **Import Starter Character**: In RisuAI, go to **Add Character → Import** and upload `risuai/character_starter.json`.
2. **Import Lorebook**: Open the character's **Lorebook → Import** tab and select `risuai/lorebook.json` (or import it as a global lorebook to share across multiple characters).
3. **Choose Your Era**: The starter card acts as a neutral World Narrator supporting both the *Isekai / Ancient Myth* track and the *Near-Future / Deep-Future Sci-Fi* track. Mentioning era or faction keywords automatically triggers the corresponding lorebook entries.

## Canon vs. Raw Archive Hygiene

- **Included (Cleaned Creative Canon):** Era timelines (`Ancient`, `Near Future`, `Future`), locations and factions (`Tumrumia`, `the Red Forest`, `Raidai`, `the Pan-Asian Economic Cooperation body`), character sketches (`Ian`, `Bern`, `Rishumer`, `Isadora`, `Isaiah`, `Leah`, `Desmon`, `Cheoyong`, `Lucifer`, `Mago`), and fictionalized worldbuilding systems.
- **Excluded (Scrubbed):** Raw KakaoTalk timestamps/handles, personal life remarks, unrelated tarot/suicide banter, explicit slurs, unverified real-world conspiracy claims, and references to 2 corrupted PNG files from the source archive (`Untitled 2.png`, `Untitled 3.png`).

## Validation

```bash
python3 scripts/validate_lorebook.py
pytest -v
```

## License

- Creative worldbuilding documents (`worldbuilding/`, `risuai/`, `README.md`): **CC-BY-SA-4.0**
- Validation scripts and tests (`scripts/`, `tests/`): **MIT**

## RisuRealm Listing & Sync

- **Target Platform:** [RisuRealm (`realm.risuai.net`)](https://realm.risuai.net)
- **Current Version:** `0.1.0` (synced with `risuai/character_starter.json` → `data.character_version`)
- **Direct Raw Lorebook URL:** [https://raw.githubusercontent.com/ohhyeongeun/open-mystery-worldview-risu/main/risuai/lorebook.json](https://raw.githubusercontent.com/ohhyeongeun/open-mystery-worldview-risu/main/risuai/lorebook.json)
- **Issues / Feedback:** [https://github.com/ohhyeongeun/open-mystery-worldview-risu/issues](https://github.com/ohhyeongeun/open-mystery-worldview-risu/issues)
- **Pull Requests:** [https://github.com/ohhyeongeun/open-mystery-worldview-risu/pulls](https://github.com/ohhyeongeun/open-mystery-worldview-risu/pulls)
- **Upload Guide:** See [`RISUREALM_UPLOAD_GUIDE.md`](RISUREALM_UPLOAD_GUIDE.md) for Korean title, summary, recommended tags, content notice, and SemVer version-bump workflow.
- **Listing Status:** `ready_for_manual_upload` — update this link once uploaded under your RisuRealm account.
