# .combo

**Agent-oriented work environment for Codex, Claude Code & Antigravity (candidate)**

ให้ AI รับผิดชอบผลลัพธ์จริงตั้งแต่เข้าใจเจตนา ลงมือทำ ตรวจสอบ ไปจนถึงรักษาความต่อเนื่องของโปรเจกต์ โดยไม่ต้องให้ผู้ใช้คอยกำกับทุกขั้นตอน

[วิธีใช้งาน](#ใช้งานอย่างไร) · [ติดตั้งและทดลอง](#ติดตั้งและทดลอง) · [Process Model](#process-model) · [Design Contract](rework/DESIGN.md) · [สถานะหลักฐาน](rework/evals/STATUS.md)

> **ให้ AI คิดเรื่องตัวงาน ไม่ใช่คิดเรื่องว่าจะใช้ Combo อย่างไร**

## Combo ช่วยอะไร

ลองนึกถึงการขอให้ AI เพิ่มระบบบันทึก Draft อัตโนมัติในแอปเดิม งานไม่ได้จบเมื่อเห็นข้อความ “Saved” บนหน้าจอ แต่ข้อมูลต้องถูกบันทึกจริง เปิดใหม่แล้วยังอยู่ และไม่ทำลายข้อมูลที่มีอยู่

| สิ่งที่ต้องการ | พฤติกรรมที่ Combo ออกแบบให้เกิด |
| --- | --- |
| ไม่ต้องสั่งทีละขั้น | เข้าใจงาน วางแผนเมื่อจำเป็น ลงมือ และตรวจผลตามขอบเขต |
| ไม่เดาเจตนา | ค้นข้อเท็จจริงเอง ตัดสินใจเรื่องที่มอบหมาย ถามเฉพาะทางเลือกสำคัญของมนุษย์ |
| ไม่ได้แค่ผลลัพธ์ที่ดูดี | สร้างกลไกจริง ตรวจพฤติกรรมด้วยหลักฐานที่ตรวจจับความผิดพลาดได้ |
| ไม่แก้ปัญหาวนหรือทิ้งหนี้ | หาสาเหตุ แก้ที่เจ้าของกลไก รักษาโครงสร้างและความรู้ระหว่างทำงาน |
| กลับมาทำงานต่อได้ | เก็บการตัดสินใจ งานที่เหลือ และหลักฐาน ณ จุดที่มีความหมาย |

Combo เป็นชุด native skills, shared methods และ project practices ไม่ใช่โมเดล AI ใหม่หรือ workflow engine ที่เข้าควบคุมทุก Action ผลลัพธ์ยังขึ้นกับโมเดล เครื่องมือ สิทธิ์ และการตรวจสอบจริง

## ใช้งานอย่างไร

**สั่งงานตามปกติได้เลย** เมื่อใช้ profile Rework ที่ติดตั้งและตรวจสอบแล้ว ไม่ต้องเรียก Skill ทุกตัวหรือเขียน Prompt แบบพิเศษ

| พิมพ์คำขอแบบนี้ | Agent ควรทำอะไร |
| --- | --- |
| “เพิ่มระบบ autosave ให้ Draft ทำจนเสร็จ” | เข้าใจ Design/Plan ตามความจำเป็น สร้างกลไก ตรวจพฤติกรรม |
| “ออกแบบก่อน ยังไม่แก้โค้ด” | สำรวจ intent และกลไก จัดทำ Design/Spec ตามขอบเขต แล้วหยุด |
| “หาสาเหตุ Draft หาย ยังไม่แก้” | Reproduce หาสาเหตุและรายงานหลักฐาน ไม่แก้ไฟล์โดยพลการ |
| “ตรวจว่าของที่ทำตรงกับ Spec ไหม” | ตรวจ artifact, contract และหลักฐาน ไม่ถือว่ามีสิทธิ์แก้ |
| “ทำต่อจากที่ค้างไว้” | ตรวจสถานะจริงและหลักฐานเดิม แล้วทำงานถัดไป |
| “ช่วยเปรียบเทียบทางเลือก” | Research และประเมินทางเลือก โดยไม่บังคับ Engineering Lifecycle |

### ใครตัดสินใจอะไร

ตัวอย่าง autosave: หากยังไม่ได้กำหนดว่าจะจัดการ Draft ที่เปิดหลายอุปกรณ์อย่างไร และแต่ละทางเลือกส่งผลต่อข้อมูลผู้ใช้ Agent ควรเสนอทางเลือกให้มนุษย์ตัดสินใจ แต่รายละเอียดเชิงเทคนิคที่อยู่ในขอบเขตมอบหมาย เช่น วิธีจัดการ timer ที่เหมาะสม ให้ Agent ตรวจและเลือกเอง

เมื่อเป้าหมายชัดเจนแล้ว ไม่ต้องขออนุมัติซ้ำทุก Task การขอ review, design-only หรือ diagnosis-only ก็ไม่ใช่การอนุญาตให้ implement หรือ publish

<details>
<summary><b>Native skills และการเรียกโดยตรง</b></summary>

Rework มี 6 ทางเข้าที่รองรับ implicit discovery และ 6 ทางเข้าที่เป็น explicit-only

| งาน | Entry |
| --- | --- |
| ออกแบบ / พัฒนา / refactor | [combo-engineering](rework/skills/combo-engineering/SKILL.md) |
| หาสาเหตุ failure / regression | [combo-diagnose](rework/skills/combo-diagnose/SKILL.md) |
| Review / verify / acceptance | [combo-assurance](rework/skills/combo-assurance/SKILL.md) |
| Research / business analysis | [combo-research](rework/skills/combo-research/SKILL.md) |
| อธิบายและพัฒนาความเข้าใจ | [combo-learning](rework/skills/combo-learning/SKILL.md) |
| สร้างเอกสาร งานภาพ สื่อ | [combo-production](rework/skills/combo-production/SKILL.md) |
| ค้น Method | [combo](rework/skills/combo/SKILL.md) |
| เตรียมโปรเจกต์เดิมให้ Agent ทำงานต่อได้ | [combo-init](rework/skills/combo-init/SKILL.md) |
| จัดการ Project Knowledge | [combo-wiki](rework/skills/combo-wiki/SKILL.md) |
| Retrospective | [combo-retro](rework/skills/combo-retro/SKILL.md) |
| ปรับ Combo หรือ Skill | [combo-author](rework/skills/combo-author/SKILL.md) |
| ติดตั้ง อัปเดต rollback | [combo-maintain](rework/skills/combo-maintain/SKILL.md) |

เรียกโดยตรงได้ด้วย `$combo-engineering` ใน Codex หรือ `/combo-engineering` ใน Claude Code ตามการรองรับของ host คำขอภาษาธรรมชาติยังสามารถเข้าถึง Method ที่เกี่ยวข้องผ่าน Policy แม้ native entry เป็น explicit-only

</details>

## Process Model

Agent ทำงานตาม Objective ปัจจุบัน ไม่ใช่รีบสร้างผลลัพธ์สุดท้ายแล้วค่อยย้อนถาม สำหรับงานใหม่หรือเปลี่ยนเจตนาที่มีผลสำคัญ เป้าหมายแรกคือ shared understanding ผ่าน Alignment; ถ้าคำตอบเป็นของผู้ใช้ ให้ถามและรอ ไม่สร้าง implementation ที่ขึ้นกับคำตอบนั้นแม้จะย้อนแก้ได้ เมื่อผลของ Objective พร้อมแล้วจึงเดินต่อ งานที่ชัดเจนหรือมี contract เดิมใช้ผลที่ยืนยันแล้วได้เลย ไม่ต้อง Grill หรือขออนุมัติซ้ำ งานทดลองที่มีขอบเขตชัดเจนอาจช่วยตัดสินใจ แต่ไม่ใช่การเลือกแทนผู้ใช้

งานเล็กใช้ inspect → change → focused check งาน Engineering ที่ซับซ้อนใช้เส้นทางปกติด้านล่าง และข้ามส่วนที่พร้อมแล้วได้ทันที

![Engineering process: understand, design, specify if needed, plan, realize task by task, assure; local hops and affected replan](docs/readme/engineering-process.svg)

### ตัวอย่าง: เพิ่ม autosave ในแอปเดิม

| Process | สิ่งที่เกิดขึ้นในงานตัวอย่าง |
| --- | --- |
| Understand | ตรวจวิธีเก็บ Draft เดิมและเงื่อนไขที่ผู้ใช้ต้องการ |
| Design | ออกแบบ state, storage, lifecycle และ failure handling |
| Specify | ระบุพฤติกรรมที่ต้องรักษา เช่น reload แล้วข้อมูลยังอยู่; ขอการตัดสินใจเมื่อจำเป็น |
| Plan | แบ่งงานตามผลลัพธ์และ dependencies จริง |
| Realize | เตรียม Task ถัดไป สร้างกลไก storage ตรวจ reload และ error cases |
| Assure | ตรวจพฤติกรรมรวมบน surface จริง รวมถึงข้อจำกัดที่ยังพิสูจน์ไม่ได้ |

หากทดสอบแล้ว Draft หาย Agent ใช้ Diagnosis เพื่อหาสาเหตุ อาจทดลองแยก hypothesis แล้วกลับไปแก้งานเดิม หากพบว่าการออกแบบ storage ผิดตั้งแต่ต้น จึงแก้ Design และ Plan เฉพาะส่วนที่ได้รับผลกระทบ ไม่เริ่มทุกอย่างใหม่

การสร้างข้อความ “Saved” หรือ test ที่ตรวจแค่ข้อความนั้นไม่เพียงพอ ต้องมีหลักฐานว่ากลไกบันทึกและกู้ข้อมูลทำงานจริง ตัวอย่างนี้อธิบาย behavior ที่ออกแบบไว้ ไม่ใช่ผลการทดลอง Agent ที่รันแล้ว

### 4 Loops — ไม่ใช่ 4 ขั้นตอน

| Loop | หน้าที่ | เส้นทาง |
| --- | --- | --- |
| Product | ทำให้ผลตรงเจตนา | Intent → Design → Realize → Accept |
| Engineering | สร้างและปรับกลไกจากหลักฐาน | Observe → Hypothesize → Act → Verify → Adapt |
| Continuity | ทำงานต่อข้าม Context | Checkpoint → Recover → Reconcile → Resume |
| Improvement | ป้องกันปัญหาซ้ำ | Finding → Causal owner → Improve → Validate |

Knowledge I/O, gardening, correction, capability engineering และ Git checkpoint เกิดระหว่างงานเมื่อมีเหตุผล Retro เป็นวงจรเฉพาะเมื่อพบปัญหาระดับวิธีทำงานหรือผู้ใช้ขอ ไม่ใช่พิธีหลังทุก bug

Research, Learning, Production และ Assurance มีวงจรของตัวเอง ไม่ต้องผ่านขั้นตอนสร้าง Software ทุกงาน

## Context Engineering & Agent Experience

Agent ไม่ต้องอ่าน Spec, Wiki และ Plan ทั้งหมดซ้ำในทุก Task แต่ดึงข้อมูลที่เกี่ยวข้องกับงานถัดไปและรักษาข้อจำกัดข้ามระบบที่มีผลจริง

![Just-in-time context: human spec, plan, wiki and actual state provide the next task context; update only what changed](docs/readme/task-context.svg)

กลับมาที่ autosave: Task สำหรับตรวจ reload ต้องรู้ contract ของ Draft, storage owner, state ที่ต้องรักษา และวิธีตรวจผลจริง ไม่จำเป็นต้องอ่านส่วนที่ไม่เกี่ยวข้องของทั้งโปรเจกต์ หาก storage contract เปลี่ยนจึง refresh ข้อมูลและ evidence ที่ได้รับผลกระทบ

Task Spec หรือ RTCC ใช้จัดข้อมูลเมื่อมีประโยชน์ ไม่ใช่ฟอร์มบังคับ ความรู้ที่ยังมีหลักฐานรองรับใช้ต่อได้ การจัดอายุ Context เป็นหลักการทำงาน ไม่ใช่คำสั่งลบ native context window

### Project environment ที่ Agent ใช้ร่วมกัน

| Artifact | ใช้ตอบคำถาม |
| --- | --- |
| `.combo/INDEX.md` | ข้อมูลและเจ้าของแต่ละเรื่องอยู่ที่ไหน |
| Human Spec | ระบบควรทำงานอย่างไร และอะไรเป็นเจตนาที่อนุมัติแล้ว |
| Wiki | Agent ต้องรู้อะไรเพื่อทำงานและตัดสินใจ |
| Plan / Work | ทำอะไรแล้ว เหลืออะไร และอะไรทำได้ต่อ |
| Code / Evidence | กลไกและผลที่สังเกตได้จริงคืออะไร |
| Capabilities | ใช้เครื่องมือใดเพื่อทำงานและตรวจผลอย่างมีประสิทธิภาพ |

Rework ต้องมี INDEX ขั้นต่ำสำหรับ managed project ที่ได้รับอนุญาตให้เขียน ส่วนโฟลเดอร์อื่นและ artifacts สร้างเท่าที่ต้องใช้ โดยอ้าง canonical owner เดิมก่อน งาน read-only หรือคำถามทั่วไปไม่ต้อง bootstrap ระบบใหม่

โปรเจกต์ใหม่ bootstrap อัตโนมัติระหว่างทำงาน ไม่ต้องเรียก Init; สำหรับโปรเจกต์ที่มีอยู่แล้วและต้องการ onboard ให้เรียก `$combo-init` (Codex) หรือ `/combo-init` (Claude Code) เพื่อสำรวจระบบ กู้คืนเจตนาและข้อจำกัด ถามแบบ Grilling เมื่อค้นเองแล้วยังมีการตัดสินใจสำคัญที่ต้องให้เจ้าของตอบ จากนั้นจัด Context และตรวจเส้นทางค้นข้อมูลสำหรับ Agent ที่ไม่รู้จักโปรเจกต์มาก่อน การมี INDEX ขั้นต่ำไม่ได้หมายความว่า onboard ครบแล้ว หลัง Init ใช้ Knowledge I/O และ Gardening ตามปกติ ไม่มี Re-init และไม่แก้ตัวโปรเจกต์โดยอัตโนมัติ

<details>
<summary><b>ดูตัวอย่างโครงสร้างและ Architecture</b></summary>

```text
.combo/
  INDEX.md
  specs/         # Human design or links to existing specs
  wiki/          # Grounded agent knowledge
  work/          # Recoverable plans and progress
  capabilities/  # Validated tools and methods
  local/         # Optional isolated scratch
```

ไม่บังคับโฟลเดอร์ทั้งหมด, database, compiler หรือ session log Spec เป็น design authority; code เป็น actual state; wiki เป็นความรู้ที่ตรวจสอบและแก้ไขได้; Git commit ไม่ใช่ design approval

| Layer | หน้าที่ |
| --- | --- |
| [Policy](rework/POLICY.md) | ข้อกำหนดร่วมและพฤติกรรมต่อเนื่อง |
| Native entries | เส้นทางปกติของงานแต่ละประเภท |
| [Method map](rework/skills/combo/SKILL.md) | ค้นเส้นทางเมื่อไม่รู้ ไม่ใช่ central router |
| [33 shared methods](rework/skills/combo/methods/) | วงจรเชิงลึกและ contextual hops |
| [5 techniques](rework/skills/combo/techniques/INDEX.md) | วิธีเฉพาะปัญหาที่ต้องการ |

Agent หลักหนึ่งตัวเป็นค่าเริ่มต้น ใช้ subcombo research/implement/verify หรือความช่วยเหลือที่เหมาะสมเมื่อคุณภาพ ความเสี่ยง หรือต้นทุนรวมคุ้มค่า ไม่บังคับ fan-out หรือเปลี่ยนโมเดลหลัก

อ่าน [ecosystem](rework/skills/combo/methods/ecosystem.md), [wiki](rework/skills/combo/methods/wiki.md), [continuity](rework/skills/combo/methods/continuity.md) และ [design contract](rework/DESIGN.md)

</details>

## ติดตั้งและทดลอง

**เลือก Profile ให้ตรงกับที่ต้องการก่อน** — Source ของ Process-guided Rework อยู่ใน main แล้ว ([PR #19](https://github.com/VVeb1250/my-combo-skills/pull/19), [PR #20](https://github.com/VVeb1250/my-combo-skills/pull/20), 11 ธันวาคม 2026) แต่ installer default ยังเป็น Legacy

| | Legacy | Rework |
| --- | --- | --- |
| Source | [skills/](skills/) | [rework/](rework/) |
| Native entries | 15 | 12 |
| Installer | Default manifest | Explicit candidate manifest |
| สถานะ | Profile เดิม | Candidate สำหรับตรวจรับก่อนเปลี่ยน default |

การ Merge ไม่ได้ติดตั้งลงเครื่องผู้ใช้หรือพิสูจน์คุณภาพของ Agent โดยอัตโนมัติ

### Global behavioral rules (always-on)

Installer ฝังเนื้อหา Policy จริงลง global instructions ของแต่ละ host ไม่ใช่ pointer ที่ให้ Agent เลือกเปิดอ่านเอง กฎ Ground before commitment และ Complete the current objective กำกับการตัดสินใจก่อนเสนอแนวทางหรือเริ่มงานที่มีผลสำคัญ โดย Policy เก็บเฉพาะกฎและ trigger สำหรับนำทาง Native Skill ให้ process ของงาน; Method ให้รายละเอียด ณ จุดที่ต้องใช้; Project Context ดึงจากเจ้าของตามผลกระทบของการตัดสินใจถัดไป ใช้ Context ที่ยังอยู่และมีหลักฐานรองรับต่อได้ ไม่อ่านทุกไฟล์ซ้ำ และ refresh เฉพาะส่วนที่ขาดหรือหมดความน่าเชื่อถือ การลดขนาด Policy ไม่ใช่หลักฐานว่าต้นทุน Token จริงลดลง ดู [global grounding evaluation](rework/evals/GLOBAL-GROUNDING.md)

| Host | Global instructions (default home) | Rework skills |
| --- | --- | --- |
| Codex | `~/.codex/AGENTS.md` และ `AGENTS.override.md` หากมี override ที่ใช้งานอยู่ | `~/.codex/skills/` |
| Claude Code | `~/.claude/CLAUDE.md` | `~/.claude/skills/` |
| Antigravity | `~/.gemini/GEMINI.md` | `~/.gemini/config/skills/` |

ติดตั้ง/อัปเดตเฉพาะ block ที่ Combo ดูแล (`<!-- BEGIN COMBO -->` ถึง `<!-- END COMBO -->`); ไม่สร้างซ้ำหรือทับคำสั่งส่วนตัวโดยเจตนา แผนและ receipt แสดงไฟล์ที่เปลี่ยน ใช้ rollback เมื่อจำเป็น เริ่ม session ใหม่แล้วตรวจ global rule และ skill discovery จริง หากใช้ `CODEX_HOME` หรือ `CLAUDE_CONFIG_DIR` ที่ไม่ใช่ default layout ต้องตรวจตำแหน่งจริงก่อน: installer เดิมยังใช้ layout ใต้ `--home` ตามตาราง ไม่ได้ remap custom config directory อัตโนมัติ

กฎนี้กำกับทุกโมเดลที่ host โหลด instructions ให้ ไม่ใช่การบังคับระดับ system prompt หรือการรับประกันว่าโมเดลปฏิบัติตาม Global rules ที่ขัดกัน, งบ context และ native overrides ยังมีผล

### ทดลอง Rework ใน disposable home

รันจาก repository root โดยแทน path ด้วย home สำหรับทดลองจริง ไม่ใช้ home ประจำ; Codex ต้องมี `.codex/config.toml` ใน home ทดลอง ตรวจ applicable migration/installer/native gates ก่อนใช้งานจริง

<details open>
<summary><b>Codex</b></summary>

ตรวจแผนและรายการไฟล์ที่จะเปลี่ยนก่อน:

```sh
python scripts/setup.py plan --home /path/to/disposable-home --manifest rework/install-manifest.json
```

เมื่อแผนถูกต้องและมีสิทธิ์ทดลองใน home นั้น:

```sh
python scripts/setup.py apply --home /path/to/disposable-home --manifest rework/install-manifest.json
python scripts/setup.py verify --home /path/to/disposable-home --manifest rework/install-manifest.json
```

</details>

<details>
<summary><b>Claude Code</b></summary>

```sh
python scripts/setup-claude.py plan --home /path/to/disposable-home --manifest rework/claude-install-manifest.json
```

หลังตรวจแผนและยืนยันขอบเขตทดลอง:

```sh
python scripts/setup-claude.py apply --home /path/to/disposable-home --manifest rework/claude-install-manifest.json
python scripts/setup-claude.py verify --home /path/to/disposable-home --manifest rework/claude-install-manifest.json
```

</details>

<details>
<summary><b>Antigravity (Rework)</b></summary>

```sh
python scripts/setup-antigravity.py plan --home /path/to/disposable-home
python scripts/setup-antigravity.py apply --home /path/to/disposable-home
python scripts/setup-antigravity.py verify --home /path/to/disposable-home
```

Rollback ด้วย `python scripts/setup-antigravity.py rollback --home /path/to/disposable-home --receipt <receipt-path>` เมื่อได้รับอนุญาตและตรวจ drift แล้ว ใช้ global GEMINI.md และ shared Rework skills ตาม [native rules](https://antigravity.google/docs/rules/) / [skills](https://antigravity.google/docs/skills/) โดยไม่ลง Codex/Claude worker adapters หรือแก้ plugin/model settings ไม่ได้ migrate Combo จากตำแหน่ง legacy Antigravity อื่นโดยอัตโนมัติ ตรวจ native routing และ explicit-only behavior บน host จริงก่อนรับรอง

</details>

จากนั้นใช้ native host กับ profile ทดลอง ตรวจ discovery/invocation และเริ่ม session ใหม่ตาม host หาก verify ไม่ผ่านให้ตรวจ receipt และ drift ก่อนทำต่อ ไม่แก้ไฟล์หรือสิทธิ์เองแบบกว้าง ๆ ใช้ [integration and migration](rework/INTEGRATION.md) และ [maintenance](rework/skills/combo/methods/maintenance.md) สำหรับ rollback และ migration โดยใช้ manifest เดิมตลอด Native recovery hooks เป็น opt-in

สำหรับ Legacy ให้ดู [README เดิมที่ตรึง revision](https://github.com/VVeb1250/my-combo-skills/blob/2ae9ef5d672288dcfa188ea31e832ae2f51c0f13/README.md) และ [Claude setup](adapters/claude/README.md) ชื่อ Skill และคำสั่ง ecosystem เดิมไม่ใช่ชุด Rework

## Evidence — สิ่งที่ตรวจแล้วและยังไม่พิสูจน์

| Revision | หลักฐาน |
| --- | --- |
| PR #19 | บันทึก repository/outcome probes, candidate/installer integration และ native routing + compact/resume บน Codex WSL และ Claude Code Windows ใน disposable profiles (native smoke แบบ read-only) |
| PR #20 | Source review, upstream fidelity, AX และ Process-guided Execution; ตรวจ static links ของ delta สุดท้าย 161 จุด |
| Latest behavioral acceptance | ยังไม่อ้างว่าผ่าน regression/native/matched evaluation ใหม่ หรือประหยัด tokens จริงจากการเปลี่ยนล่าสุด |

รัน structural และ installer integration checks จาก repository root:

```sh
python -B -m unittest discover -s rework/tests -v
python -B -m unittest discover -s tests -p test_rework_integration.py -v
```

ดู [evaluation protocol](rework/evals/README.md) และ [evidence status](rework/evals/STATUS.md) สำหรับข้อจำกัดและการทดสอบจริง การวัดควรดู actual accepted outcome, context usage, rework, user intervention และ total cost ไม่ใช่เพียงจำนวน tests หรือ skill invocations

## อ่านต่อ

[Rework overview](rework/README.md) · [Human design contract](rework/DESIGN.md) · [Process interface](rework/evals/PROCESS-INTERFACE.md) · [AX refinement](rework/evals/AX-REFINEMENT.md)

พัฒนาจากกลไกของ Karpathy, Ponytail, Matt Pocock, ECC และ Lauren (pstack) โดยสกัด behavior ที่มีประโยชน์ ไม่บังคับโหลด source ทั้งหมด ดู [source synthesis](rework/SOURCES.md), [targeted fidelity](rework/evals/TARGETED-FIDELITY.md), [automation fidelity](rework/evals/AUTOMATION-FIDELITY.md) และ [native adapters](rework/adapters/README.md) สำหรับ provenance และขอบเขตการตรวจต้นฉบับ
