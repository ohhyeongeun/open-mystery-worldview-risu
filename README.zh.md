[한국어](README.md) | [English](README.en.md) | [简体中文](README.zh.md)

# Open Mystery Worldview — RisuAI 版

> **创作虚构说明：** 本仓库中的所有世界观设定、人物、事件、年表、势力及 lorebook（世界书）条目，均为**用于互动角色扮演（RisuAI）与共同创作的纯虚构（Creative Fiction）**。它们与真实的历史、科学、医学事实或真实人物、团体无关，原 Notion 存档中混入的原始聊天记录、时间戳、私人闲聊和非公开言论均已全部删除。
>
> 本仓库中的所有设定、人物、年表、势力和 lorebook 条目，均为为 **RisuAI** 互动角色扮演和开源共同叙事而构建的**纯创作虚构**。它们并非客观的现实主张。原 Notion 导出中的原始聊天时间戳、私人闲聊和损坏的媒体引用均已清除。

## 仓库结构

- `risuai/lorebook.json` — 与 RisuAI / Character Card v2 兼容的 lorebook（`keys`、`comment`、`content`、`insertion_order`、`enabled`，以及标准 CCv2 字段）。
- `risuai/character_starter.json` — 干净的入门 Character Card v2（CCv2）模板，可直接导入 RisuAI 作为世界叙述者 / GM 卡使用。
- `worldbuilding/` — 按时代、势力、人物和推测性概念分开的、已清理的 Markdown 正典文档：
  - `worldbuilding/eras/` — `ancient.md`（古代）、`near-future.md`（近未来）、`deep-future.md`（未来）
  - `worldbuilding/factions/` — `locations-and-factions.md`（图姆鲁米亚、红色森林、拉伊达伊、泛亚洲经济合作体等）
  - `worldbuilding/characters/` — `isekai-cast.md`（伊恩、贝尔恩、里舒默、伊莎多拉、以赛亚、莱娅、德斯蒙等）
  - `worldbuilding/concepts/` — `worldview-systems.md`（魔法-科学同一论、耳虫审查事件、2123 AI 伦理法、信号评估量表）
- `scripts/validate_lorebook.py` — 架构、完整性以及 PII/时间戳卫生验证器。
- `tests/test_lorebook.py` — 验证 lorebook 完整性和清理规则的自动化 `pytest` 测试套件。
- `LICENSE` — 双重许可证（创作设定与 JSON 数据为 `CC-BY-SA-4.0`，脚本与测试为 `MIT`）。

## 如何导入 RisuAI

### 中文指南
1. **导入角色卡**：在 RisuAI 中选择**添加角色 → 从文件导入（Import）**，然后上传 `risuai/character_starter.json`。
2. **导入 lorebook**：在已导入角色的 **Lorebook（世界书）→ 导入（Import）** 中选择 `risuai/lorebook.json`。
   - 也可以将其登记为**全局 lorebook**，在多个角色之间共享。
3. **切换场景**：入门卡是同时支持**古代神话 / 异世界奇幻（图姆鲁米亚·红色森林）**和**近未来·远未来科幻（拉伊达伊·后人类主义）**的**世界观叙述者（World Narrator）**模板。在第一条消息或对话开始时指定想要的时代，相应的关键词条目就会自动激活。

### 英文指南（中文译述）
1. **导入入门角色**：在 RisuAI 中进入**添加角色 → 导入**，上传 `risuai/character_starter.json`。
2. **导入 lorebook**：打开该角色的 **Lorebook → 导入**选项卡，选择 `risuai/lorebook.json`（或将其作为全局 lorebook 导入，以便在多个角色之间共享）。
3. **选择时代**：入门卡作为中立的世界叙述者，同时支持*异世界 / 古代神话*路线和*近未来 / 远未来科幻*路线。提及时代或势力关键词会自动触发相应的 lorebook 条目。

## 正典与原始存档的区分

- **包含（已清理的创作正典）：** 时代年表（`古代`、`近未来`、`未来`）、地点与势力（`图姆鲁米亚`、`红色森林`、`拉伊达伊`、`泛亚洲经济合作体`）、人物速写（`伊恩`、`贝尔恩`、`里舒默`、`伊莎多拉`、`以赛亚`、`莱娅`、`德斯蒙`、`处容`、`路西法`、`玛戈`），以及虚构化的世界观系统。
- **排除（已清除）：** KakaoTalk 原始时间戳/账号、私人生活言论、无关的塔罗/自杀闲聊、露骨的辱骂、未经证实的现实阴谋论主张，以及源存档中 2 个损坏的 PNG 文件的引用（`Untitled 2.png`、`Untitled 3.png`）。

## 验证运行

```bash
python3 scripts/validate_lorebook.py
pytest -v
```

## 许可证

- 创作世界观文档（`worldbuilding/`、`risuai/`、`README.md`）：**CC-BY-SA-4.0**
- 验证脚本和测试（`scripts/`、`tests/`）：**MIT**

## RisuRealm 上架与同步

- **目标平台：** [RisuRealm（`realm.risuai.net`）](https://realm.risuai.net)
- **当前版本：** `0.1.0`（与 `risuai/character_starter.json` → `data.character_version` 同步）
- **Lorebook 原始文件直链：** [https://raw.githubusercontent.com/ohhyeongeun/open-mystery-worldview-risu/main/risuai/lorebook.json](https://raw.githubusercontent.com/ohhyeongeun/open-mystery-worldview-risu/main/risuai/lorebook.json)
- **问题 / 反馈：** [https://github.com/ohhyeongeun/open-mystery-worldview-risu/issues](https://github.com/ohhyeongeun/open-mystery-worldview-risu/issues)
- **拉取请求：** [https://github.com/ohhyeongeun/open-mystery-worldview-risu/pulls](https://github.com/ohhyeongeun/open-mystery-worldview-risu/pulls)
- **上传指南：** 韩语标题、摘要、推荐标签、内容说明和 SemVer 版本提升流程见 [`RISUREALM_UPLOAD_GUIDE.md`](RISUREALM_UPLOAD_GUIDE.md)。
- **上架状态：** `ready_for_manual_upload` — 在你的 RisuRealm 账号下上传后更新此链接。
