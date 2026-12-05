# FIR Risk INTEL-68 — Victims Stopped Paying. Now Ransomware Targets Recovery.

**Type:** `TREND`
**Date:** December 7, 2026
**Platform Source:** FIR SIGNALS 2026, Signal 04 "Recovery time sets the bill." (Mandiant M-Trends 2026, Verizon DBIR 2026, Intel 471 2026 Outlook)

![FIR Risk INTEL-68 key fact](images/intel-68-victims-stopped-paying.png)

---

## The INTEL

**Most ransomware victims now refuse to pay. So attackers aim at the one thing that lets you refuse: your ability to recover. Mandiant now calls ransomware "a resilience problem," and backups are the last thing attackers destroy before they ask for money.**

What the sources show:

- **Fewer pay, the attacks continue.** In Verizon's data, 69% of ransomware victims didn't pay, up from 65% a year earlier. Intel 471 counted more than 6,800 data-extortion events in 2025, "an increase of about 63%."
- **The target moved.** Mandiant: ransomware operators "have increasingly prioritized denying targeted organizations the ability to recover." They do it "by attacking identity services, virtualization management planes, and backup infrastructure," which reduces "an organization's ability to recover while maximizing the pressure to pay."
- **Backups go last.** "The final and often most devastating stage of the compromise is the destruction of backups." Attackers map the backup setup first, through "admin consoles and documentation repositories." In one case, stolen credentials let them "wipe millions of backup objects from cloud storage, and delete dozens of local system backups."
- **Immutable is not the whole answer.** In another case the backup data sat on immutable storage and survived. But the attackers deleted the backup configurations, so the data "became inaccessible through the backup platform user interface and required a lengthy engagement with the vendor of the backup solution to start recovery."

---

## Why It Matters

A backup you can't reach in time doesn't shorten an outage. Mandiant's conclusion is blunt: recovery models built on endpoint protection "or traditional backup restoration at the endpoint layer are no longer sufficient."

This is why Signal 04 is a signal this year. Paying is no longer the main decision, because most victims don't. The cost is set by how long you're down, and attackers now work on making that as long as possible.

**Our read:** the question to ask is not "do we have backups?" but "can we still reach clean copies and use them if the attacker controls the systems we'd normally restore through?"

---

## What To Do — One Key Action

**Test a restore that assumes the attacker already controls your backup console, your identity system and your hypervisors. Can you reach clean copies, restore core operations from an isolated environment, and how long does it take?**

---

## MITRE ATT&CK

- **T1490 — Inhibit System Recovery** (2.7% of Mandiant's 2025 investigations): deleting or disabling backups and recovery features
- **T1486 — Data Encrypted for Impact** (17.7%) · **T1485 — Data Destruction** (2.2%)
- MITRE mitigations listed in SIGNALS: M1053 Data Backup · M1018 User Account Management · M1028 Operating System Configuration · M1040 Behavior Prevention on Endpoint

**MITRE ATLAS** (attacks on AI systems, v2026.11)

- No ATLAS technique covers backup destruction on its own. The AI side of this signal, AI agents that can delete data (AML.T0101), is INTEL-70.

---

## Learn More

- [FIR SIGNALS 2026](/reports/signals-2026/) — Signal 04, plus the MITRE ATT&CK appendix in the PDF
- [Mandiant M-Trends 2026](https://cloud.google.com/security/resources/m-trends) — Primary source ("Ransomware is Now a Resilience Problem")
- [Verizon 2026 Data Breach Investigations Report](https://www.verizon.com/business/resources/reports/dbir/) — Primary source
- [Intel 471 — 2026 Cyber Threat Trends & Outlook Report](https://intel471.com/resources/reports/2026-cyber-threat-trends-outlook-report) — Primary source
- [FIR Risk INTEL-28 — The Ransom Bluff](/intel/intel-28-the-ransom-bluff/) — why fewer victims pay

---

*Powered by [FIR Risk Platform](https://firrisk.ai/platform/) — AI-driven threat intelligence for enterprise risk leaders.*

---

## LINKEDIN POST

```
Victims stopped paying. Now ransomware targets recovery.

Most ransomware victims now refuse to pay: 69% in Verizon's latest data. The attacks haven't stopped. Intel 471 counted data-extortion events up about 63% in 2025.

So attackers changed targets. Mandiant now calls ransomware "a resilience problem": operators "have increasingly prioritized denying targeted organizations the ability to recover," going after identity, virtualization and backups.

Backups go last. In one case, stolen credentials were used to "wipe millions of backup objects from cloud storage."

Even immutable backups aren't the whole answer. In another case the data survived, but the attackers deleted the backup configurations, and recovery "required a lengthy engagement with the vendor of the backup solution to start."

The action: test a restore that assumes the attacker already controls your backup console, identity system and hypervisors. Can you reach clean copies, and how long does it take?

FIR Risk INTEL-68 · SIGNALS 2026, Signal 04

#Ransomware #CyberResilience #BusinessContinuity #CISO #RiskManagement
```

## X POST

Most ransomware victims now refuse to pay. So attackers go after your ability to recover: identity, hypervisors, and backups last.

Test a restore that assumes the attacker controls your backup console. Can you still reach clean copies?

Full INTEL → FIR Risk INTEL-68

#Ransomware #CyberResilience

---

## KEY FACT VISUAL

```yaml
kind: "bars"
bars:
  - {label: "A year earlier", value: 65, display: "65%"}
  - {label: "Latest", value: 69, display: "69%"}
caption: "Ransomware victims who didn't pay"
source: "Verizon DBIR 2026"
```

---

## SOURCE DATA

**Editorial Frame:**
SIGNALS INTEL series, Signal 04, INTEL 1 of 3: what changed this year and why it is a signal. Distinct from INTEL-17 (extortion ecosystem turmoil), INTEL-28 (refusal curve, leak-site bluff) and INTEL-33 (Securing Nations loss curve). New here: Mandiant's 2026 special report on recovery denial and its backup cases. Bruce 11/30: INTELs post on work days only, so INTEL-68 moved Sun 12/6 → Mon 12/7.

**Fact-Check Notes (verified Nov 30, 2026 against SIGNALS source texts; page = printed page):**
- DBIR 2026 p11: "69% of ransomware victims didn't pay"; "from 65% in 2024 to 69%".
- Intel 471 2026 Outlook p6: "We reported over 6,800 breach events associated with data extortion intrusions in 2025, an increase of about 63% compared to the previous year."
- M-Trends 2026 p61 ("Ransomware is Now a Resilience Problem"): "Ransomware operators and affiliates have increasingly prioritized denying targeted organizations the ability to recover"; "This allows ransomware operators and affiliates to reduce an organization's ability to recover while maximizing the pressure to pay. They do this by attacking identity services, virtualization management planes, and backup infrastructure."; "organizational survivability predicated on Endpoint Detection and Response (EDR) or traditional backup restoration at the endpoint layer are no longer sufficient recovery models."
- M-Trends 2026 p62 ("Targeting Safety Nets"): "The final and often most devastating stage of the compromise is the destruction of backups. Attackers actively perform reconnaissance on backup architectures, accessing admin consoles and documentation repositories"; "wipe millions of backup objects from cloud storage, and delete dozens of local system backups"; "While the backup data was held on immutable storage and not destroyed, it became inaccessible through the backup platform user interface and required a lengthy engagement with the vendor of the backup solution to start recovery."
- ATT&CK frequencies: M-Trends 2026 appendix p101 (T1486 17.7%, T1490 2.7%, T1485 2.2%). SIGNALS appendix p17 lists T1486, T1657, T1490 and mitigations M1053, M1018, M1028, M1040. T1485 added from the same M-Trends table.
- "a resilience problem": paraphrase of Mandiant's heading "Ransomware is Now a Resilience Problem" (quoted words are from the heading).

**MITRE ATLAS (v2026.11, released Nov 27, 2026; atlas-data dist/v6/ATLAS-2026.11.yaml, checked Nov 30):** searched techniques and mitigations for backup/recovery; none covers backup destruction directly. AML.T0101 (Data Destruction via AI Agent Tool Invocation) carried to INTEL-70. NOTE: ATLAS moved to a new data format (v6) and calendar versioning; dist/ATLAS.yaml (v5.6.0, used for INTEL-59–67) is now marked deprecated. IDs used earlier in the series (T0049, T0012, T0040, T0109, T0010.005, M0014, M0016, M0019, M0023, M0024) all still exist in 2026.11.

**FIR Risk Editorial Position:** "the question to ask is not do we have backups…" and the key action are FIR's read of Mandiant's findings.
