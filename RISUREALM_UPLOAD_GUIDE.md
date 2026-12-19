# RisuRealm 업로드 & GitHub 동기화 가이드 (v0.1.0)

이 문서는 **`Open Mystery Worldview`** 창작 세계관 스타터 카드를 [RisuRealm (`realm.risuai.net`)](https://realm.risuai.net)에 올리고, GitHub 저장소와 양방향으로 연동·관리하기 위한 실무 체크리스트입니다.

## 1. RisuRealm 등록용 메타데이터 (복사·붙여넣기용)

- **카드 이름 (Title / KO):** `오픈 미스테리 기록관 — Open Mystery Worldview (v0.1.0)`
- **제작자 (Creator):** `ohhyeongeun`
- **버전 (Version):** `0.1.0`
- **한 줄 요약 (Summary / KO):**
  > 고대 신화(마고·처용·녹녀부인), 이세계 판타지(툼루미아·붉은 숲·이사도라·레아), 근미래 SF(라이다이·이어웜 검열 사고·2123 AI 윤리법), 먼 미래 포스트휴먼 시대를 넘나드는 오픈소스 창작 허구 롤플레잉 내레이터 카드 (23개 로어북 내장).
- **권장 태그 (Recommended Tags):**
  `korean`, `worldbuilding`, `lorebook`, `isekai`, `scifi`, `gm-card`, `open-source`, `fiction`, `risuai`, `risurealm`
- **안전·콘텐츠 안내 (Safety / Content Note):**
  - **순수 창작 허구(Original Creative Fiction):** 실제 역사·과학·종교·의학적 주장이나 실존 인물·단체와 무관합니다.
  - 원본 개인 노트에서 비공개 채팅 타임스탬프·실명/연락처·개인 잡담·민감 발언을 모두 제거하고 안전하게 정제한 텍스트만 포함했습니다.
  - 전 연령~일반 판타지/SF 롤플레잉 범위에 맞춰 작성되었습니다.

## 2. 업로드 파일

- **카드 본체 (내장 로어북 포함, CCv2):** `risuai/character_starter.json`
- **단독 로어북 (다른 카드와 공유용):** `risuai/lorebook.json`

## 3. GitHub ↔ RisuRealm 양방향 연동 & 버전 동기화 규칙

1. **카드 → GitHub 링크:** `risuai/character_starter.json`의 `creator_notes` 및 `extensions`에 아래 주소가 이미 포함되어 있습니다.
   - GitHub 저장소: https://github.com/ohhyeongeun/open-mystery-worldview-risu
   - 단독 로어북 Raw 다운로드: https://raw.githubusercontent.com/ohhyeongeun/open-mystery-worldview-risu/main/risuai/lorebook.json
   - 설정 제안 / 버그 제보: https://github.com/ohhyeongeun/open-mystery-worldview-risu/issues
   - 기여 / PR: https://github.com/ohhyeongeun/open-mystery-worldview-risu/pulls
2. **GitHub → RisuRealm 링크:** RisuRealm 업로드가 완료되면 카드의 공개 URL을 아래 표와 `README.md`, `risuai/lorebook.json`의 `extensions.risurealm_url`에 기록합니다.
3. **버전 범프 규칙 (SemVer):**
   - `PATCH` (`0.1.0` → `0.1.1`): 오탈자, 트리거 키워드 추가/수정, 설명 다듬기
   - `MINOR` (`0.1.0` → `0.2.0`): 새 인물·세력·사건 로어북 항목 추가
   - `MAJOR` (`0.1.0` → `1.0.0`): 정본 연대기 개편 또는 비호환 스키마 변경
   - 변경 후 `python3 scripts/validate_lorebook.py && pytest -v` 통과 확인 → GitHub 푸시 → RisuRealm 카드 업데이트.

## 4. RisuRealm 업로드 상태

| 항목 | 현재 상태 |
| --- | --- |
| GitHub 저장소 | `ohhyeongeun/open-mystery-worldview-risu` |
| 카드 버전 | `0.1.0` |
| RisuRealm 카드 URL | [https://realm.risuai.net/character/47d06801-71f0-4473-9dc5-4c30ad75ece0](https://realm.risuai.net/character/47d06801-71f0-4473-9dc5-4c30ad75ece0) |
| 동기화 상태 | `synced` |
