# .combo — Agent-oriented work environment

สำหรับ **Codex และ Claude Code** ให้ Agent ทำงานตามเจตนาของผู้ใช้ สร้างผลลัพธ์จริง ตรวจสอบได้ และดูแลสภาพแวดล้อมของโปรเจกต์ไปพร้อมกัน โดยใช้ต้นทุนรวมอย่างเหมาะสม

แนวคิดหลักคือ **ให้ AI คิดเรื่องตัวงาน ไม่ใช่คิดเรื่องว่าจะใช้ Combo อย่างไร** พัฒนาจากกลไกของ Karpathy, Ponytail, Matt Pocock, ECC และ Lauren (pstack) โดยสกัดพฤติกรรมที่มีประโยชน์มาใช้ร่วมกัน ไม่บังคับให้โหลดต้นฉบับทั้งหมดหรือใช้หลาย Agent ทุกงาน

## สถานะปัจจุบัน

**Process-aware I5 และ Process-guided Execution อยู่ใน `main` แล้ว** ผ่าน [PR #19](https://github.com/VVeb1250/my-combo-skills/pull/19) และ [PR #20](https://github.com/VVeb1250/my-combo-skills/pull/20) (11 ธันวาคม 2026)

Repository ยังมีสอง installation profiles ที่ต้องแยกให้ชัด:

| Profile | Source | การติดตั้ง |
| --- | --- | --- |
| Legacy | [`skills/`](skills/) | ค่าเริ่มต้นของ installer เดิม: 15 native entries |
| Rework | [`rework/`](rework/) | เลือก manifest โดยตรง: 11 native entries, 33 shared methods, 5 techniques |

การ Merge source ไม่ได้เปลี่ยน default installation และไม่ได้ติดตั้งลงเครื่องผู้ใช้โดยอัตโนมัติ Rework เป็น candidate สำหรับทดสอบ/ตรวจรับก่อนเปลี่ยน default หรือใช้งานจริงตามขอบเขตที่ได้รับอนุญาต

## ทำงานอย่างไร

งานเล็กที่เข้าใจแล้วให้ตรวจส่วนที่เกี่ยวข้อง ลงมือ และตรวจผลโดยตรง งานขนาดใหญ่มีเส้นทางปกติตามประเภทงาน พร้อมเลือกใช้ Method เฉพาะเมื่อจำเป็น

```mermaid
flowchart TD
    A[User intent] --> B[Understand]
    B --> C[Design]
    C --> D[Specify if needed]
    D --> E[Plan]
    E --> F[Prepare next ready task]
    F --> G[Realize and verify]
    G --> H[Update plan and evidence]
    H -->|More ready work| F
    H -->|Requested scope ready| I[Assure integrated outcome]
    I --> J[Requested result]
    G -. Local failure .-> K[Diagnosis or experiment]
    K -. Continue task .-> G
    I -. Invalid earlier premise .-> L[Revise affected design and plan]
    L --> F
```

เส้นทางนี้เป็น Engineering Process ไม่ใช่ checklist บังคับ เริ่มได้จากจุดที่งานค้างอยู่ ข้ามสิ่งที่พร้อมแล้ว ย้อนแก้เฉพาะส่วนที่เสียความถูกต้อง และหยุดเมื่อถึงขอบเขตที่ผู้ใช้ขอ งาน research, learning, production และ review มีวงจรของตัวเอง

### สี่วงจรที่ทำงานร่วมกัน

| Loop | กระบวนการ |
| --- | --- |
| Product | Intent → Design → Realize → Accept |
| Engineering | Observe → Hypothesize → Act → Verify → Adapt |
| Continuity | Checkpoint → Recover → Reconcile → Resume |
| Improvement | Finding → Causal owner → Improve → Validate |

ไม่ใช่สี่ขั้นตอนที่ต้องรันเรียงกัน การดูแลความรู้, gardening, correction, capability engineering และ Git checkpoint เกิดในจังหวะงานจริงเมื่อมีประโยชน์ ส่วน retro ใช้เมื่อพบปัญหาระดับกระบวนการหรือผู้ใช้ขอ ไม่ใช่หลังทุก bug

## ใช้งาน Rework

สั่งงานตามปกติได้ทั้งภาษาไทยและอังกฤษ ไม่จำเป็นต้องจำชื่อ Method:

| งาน | Native entry |
| --- | --- |
| ออกแบบระบบ พัฒนา feature หรือ refactor | [`combo-engineering`](rework/skills/combo-engineering/SKILL.md) |
| วิเคราะห์ต้นเหตุของ bug หรือ regression | [`combo-diagnose`](rework/skills/combo-diagnose/SKILL.md) |
| Review, verification และตรวจ acceptance | [`combo-assurance`](rework/skills/combo-assurance/SKILL.md) |
| Research, technical inquiry และ business analysis | [`combo-research`](rework/skills/combo-research/SKILL.md) |
| สร้างบทเรียนและพัฒนาความเข้าใจ | [`combo-learning`](rework/skills/combo-learning/SKILL.md) |
| สร้างหรือแก้ไขเอกสาร งานภาพ และสื่อ | [`combo-production`](rework/skills/combo-production/SKILL.md) |

อีก 5 entries เป็น explicit-only: [`combo`](rework/skills/combo/SKILL.md) สำหรับค้นเส้นทาง, [`combo-wiki`](rework/skills/combo-wiki/SKILL.md) สำหรับจัดการความรู้, [`combo-retro`](rework/skills/combo-retro/SKILL.md) สำหรับ retrospective, [`combo-author`](rework/skills/combo-author/SKILL.md) สำหรับปรับระบบ และ [`combo-maintain`](rework/skills/combo-maintain/SKILL.md) สำหรับดูแล installation

เรียกโดยตรงได้ด้วย `$combo-engineering` ใน Codex หรือ `/combo-engineering` ใน Claude Code ตามการรองรับของ host; คำขอภาษาธรรมชาติที่ตรงกับงานสามารถเข้าถึง Method ผ่าน Policy ได้แม้ entry นั้นเป็น explicit-only

ตัวอย่าง: “ออกแบบระบบนี้ก่อน ยังไม่ implement”, “ทำ feature นี้จนเสร็จและตรวจ behavior จริง”, “หาสาเหตุ bug ยังไม่แก้”, “ทำต่อจาก spec และ plan ที่มี”, “retro ว่าทำไม Agent ถึงแก้งานวนหลายรอบ”

## Architecture และ Agent Experience (AX)

- **[Policy](rework/POLICY.md):** ข้อกำหนดร่วมและพฤติกรรมต่อเนื่อง
- **Native entries:** เส้นทางทำงานตามผลลัพธ์ที่ผู้ใช้ต้องการ
- **[Method map](rework/skills/combo/SKILL.md):** Index + hopping เมื่อไม่รู้เส้นทาง ไม่ใช่ central controller
- **[Shared methods](rework/skills/combo/methods/):** วงจรทำงานเชิงลึก รวม discovery/grilling, design, specification, planning, realization, diagnosis และ assurance
- **[Techniques](rework/skills/combo/techniques/INDEX.md):** เปิดเฉพาะปัญหาที่ต้องการวิธีตรวจหรือความรู้เฉพาะทาง

Context Engineering ใช้ความรู้เดิมที่ยังถูกต้อง ดึงเฉพาะข้อมูลที่ขาดหรือเปลี่ยน และเตรียม Task แบบ just-in-time จาก Plan, Spec, Wiki, source และ evidence ไม่สร้าง Task Spec/RTCC ใหม่เพื่อให้ครบพิธีกรรม ไม่อ้างว่าสั่งลบ native context ได้ด้วย prompt

Behavioral engineering เน้นกลไกจริงที่ตอบสนองต่อ input/state/constraints, independent expectations, TDD เมื่อเหมาะสม, causal diagnosis และการตรวจผลจริง ไม่ hardcode เพื่อผ่านตัวอย่างหรือทำให้ test เขียวโดยลดมาตรฐาน

Agent หลักหนึ่งตัวเป็นค่าเริ่มต้น ใช้ subcombo research/implement/verify หรือผู้ช่วยที่เก่งกว่าเมื่อคุณภาพ ความเสี่ยง หรือต้นทุนรวมคุ้มค่า ไม่บังคับ fan-out, model switch, tracker หรือ workflow engine

## Project environment

Rework ต้องมี `.combo/INDEX.md` ขั้นต่ำใน managed project ที่ได้รับอนุญาตให้เขียน ไม่สร้าง ecosystem ในงาน read-only หรือคำถามทั่วไป โครงสร้างอื่นเพิ่มตามความจำเป็นและใช้เอกสาร/เครื่องมือเดิมเป็น canonical owner ก่อน

```text
.combo/
  INDEX.md       # navigation and orientation
  specs/         # human-readable design authority (or links)
  wiki/          # agent-facing project knowledge
  work/          # recoverable plan and progress
  capabilities/  # validated project-specific tools
  local/         # optional isolated scratch
```

Human Spec อธิบายเจตนาและกลไกให้มนุษย์ตรวจสอบ; Wiki สกัดความรู้ที่ Agent ต้องใช้; Plan เก็บงานที่พร้อมและที่เหลือ; code/evidence บอกสภาพจริง ไม่ใช่หลักฐานว่า design ได้รับอนุมัติแล้ว ไม่บังคับ folder ทั้งหมด, database, compiler หรือ session log

ดู [ecosystem](rework/skills/combo/methods/ecosystem.md), [knowledge I/O](rework/skills/combo/methods/wiki.md) และ [continuity](rework/skills/combo/methods/continuity.md)

## ติดตั้งและทดลอง

ใช้ installer เดิมที่มี ownership, receipt และ rollback ไม่ต้องติดตั้ง runtime ใหม่ ก่อนทดลอง Rework ให้ตรวจ migration, native discovery และสถานะ evidence ของ revision ที่จะใช้ เริ่มด้วย disposable home (แทนที่ path ตัวอย่างด้วย home สำหรับทดสอบ; Codex ต้องมี `.codex/config.toml`):

```sh
python scripts/setup.py plan --home /path/to/disposable-home --manifest rework/install-manifest.json
python scripts/setup-claude.py plan --home /path/to/disposable-home --manifest rework/claude-install-manifest.json
```

รันจาก repository root ดู [integration and migration](rework/INTEGRATION.md) และ [maintenance](rework/skills/combo/methods/maintenance.md) ก่อน apply/verify/rollback; ใช้ manifest เดิมของ profile ที่เลือกตลอดการทดลอง ไม่สลับไป default โดยไม่ตั้งใจ Native recovery hooks เป็น opt-in และไม่เพิ่มสิทธิ์เอง

สำหรับ legacy profile ให้ดู [README เดิมที่ตรึง revision](https://github.com/VVeb1250/my-combo-skills/blob/2ae9ef5d672288dcfa188ea31e832ae2f51c0f13/README.md), [Claude setup](adapters/claude/README.md) และ installer เดิม ชื่อ skill, workflow, project_kb และผล benchmark ในเอกสารเดิมเป็นของ legacy profile ไม่ใช่ Rework

## Evidence และการทดสอบ

PR #19 บันทึกผล repository/outcome probes, candidate/installer integration และ native routing + compact/resume ของ Codex บน WSL และ Claude Code บน Windows ใน disposable profiles ที่ revision ก่อน PR #20; native smoke เป็น read-only case

PR #20 เพิ่ม upstream fidelity, AX และ Process-guided Execution มีการตรวจ source และ static links ของ delta สุดท้าย 161 จุด; ไม่ได้นำผลทดสอบของ revision ก่อนหน้ามาอ้างว่า revision ล่าสุดผ่านแล้ว

รัน structural/fixture และ installer integration suites จาก repository root:

```sh
python -B -m unittest discover -s rework/tests -v
python -B -m unittest discover -s tests -p test_rework_integration.py -v
```

ยังต้องตรวจผลของ revision ล่าสุดด้วย native activation/recovery/hard-stop และ matched agent evaluation เพื่อวัด actual outcome, context usage, rework, user intervention และ total cost ไม่ถือว่าการ Merge, จำนวน links หรือ metadata ที่ถูกต้องพิสูจน์ behavioral quality หรือ token savings

## อ่านต่อ

- [Rework overview](rework/README.md) และ [Human design contract](rework/DESIGN.md)
- [Process interface review](rework/evals/PROCESS-INTERFACE.md), [AX refinement](rework/evals/AX-REFINEMENT.md)
- [Source synthesis](rework/SOURCES.md), [targeted fidelity](rework/evals/TARGETED-FIDELITY.md), [automation fidelity](rework/evals/AUTOMATION-FIDELITY.md)
- [Evaluation protocol](rework/evals/README.md), [evidence status](rework/evals/STATUS.md), [native adapters](rework/adapters/README.md)

Legacy source provenance, historical A/B results และ licenses ยังเก็บไว้ใน repository และ [README เดิมที่ตรึง revision](https://github.com/VVeb1250/my-combo-skills/blob/2ae9ef5d672288dcfa188ea31e832ae2f51c0f13/README.md)
