# FIR Risk INTEL-74 — AI Use at Work Tripled. Two in Three Sign In With a Personal Account.

**Type:** `TREND`
**Date:** December 18, 2026
**Platform Source:** FIR SIGNALS 2026, Signal 05 "Your own AI is the risk you control." (Verizon DBIR 2026)

![FIR Risk INTEL-74 key fact](images/intel-74-ai-use-tripled.png)

---

## The INTEL

**The share of employees who use AI regularly on their work devices tripled in a year, from 15% to 45%. Two in three of the people using AI services sign in with an account the company doesn't control. This is the part of AI risk that sits inside your own walls.**

What Verizon's 2026 Data Breach Investigations Report found:

- **Use tripled.** "45% of employees are now considered regular users of AI (authorized or not) on their corporate devices, up from 15% in the previous year." Regular means at least once every 15 days.
- **Most accounts are personal.** "67% percent of users are using non-corporate accounts on their corporate devices to access AI services." That is down slightly from 72% a year earlier.
- **Company data goes in.** "The most common data submitted to external AI models was source code, by a large margin," followed by images and other structured data. In 3.2% of the data-loss events Verizon reviewed, research and technical documents were uploaded.
- **The browser too.** "The average company had more than 15% of users with unauthorized AI extensions installed on their browsers."

Verizon calls this "Shadow AI": AI use the organization hasn't approved and can't see. It is now the third most common non-malicious insider action in Verizon's data-loss dataset, "a fourfold increase from last year."

---

## Why It Matters

When an employee pastes company data into an AI service under a personal account, the company has no contract with that service for that data, no record of what was shared and no way to take it back. Verizon's words: these systems "exist outside of the control of the organizations and can represent a significant risk for data leakage."

Nobody in this picture is attacking the company. As [INTEL-26](/intel/intel-26-the-convenient-insider/) showed, the leading motive in privilege misuse is now convenience. People use AI because it helps them do their work.

**Our read:** the use is already here, so the practical question is whose account it runs on. Moving it onto accounts the company controls restores the contract, the record and the off switch. Verizon makes the same point about long-standing practice: "Just because there's a new toy to play with doesn't mean we should ignore decades of data governance and third-party risk management practices."

This is the first half of the SIGNALS board question for Signal 05: "Which AI tools and agents are in use across our company, approved or not, and who owns each one?"

---

## What To Do — One Key Action

**Give employees an approved AI tool they sign in to with a company account. Then measure how much AI use on company devices still runs on personal accounts, and report that number until it falls.**

---

## MITRE ATT&CK

- **Not technique-specific.** This INTEL is about employees' own use of AI, not an attack. Verizon classes it as a non-malicious insider action.
- For the attack side of Signal 05, see the MITRE ATT&CK and ATLAS appendix in SIGNALS 2026 and [INTEL-76](/intel/intel-76-prompt-injection-wont-be-solved/).

---

## Learn More

- [FIR SIGNALS 2026](/reports/signals-2026/) — Signal 05, with the board question and the appendix for security teams
- [Verizon 2026 Data Breach Investigations Report](https://www.verizon.com/business/resources/reports/dbir/) — Primary source
- [FIR Risk INTEL-26 — The Convenient Insider](/intel/intel-26-the-convenient-insider/) — Why convenience now leads insider data loss
- [FIR Risk INTEL-41 — The Browser Reads Your AI Chats](/intel/intel-41-the-browser-reads-your-ai-chats/) — Fake AI browser extensions

---

*Powered by [FIR Risk Platform](https://firrisk.ai/platform/) — AI-driven threat intelligence for enterprise risk leaders.*

---

## LINKEDIN POST

```
AI use at work tripled in a year. Two in three of the people using it sign in with a personal account.

From Verizon's 2026 Data Breach Investigations Report:

45% of employees are now regular users of AI on their corporate devices, up from 15% a year earlier.

67% of users reach AI services through non-corporate accounts on those devices.

The most common data submitted to external AI models was source code, "by a large margin."

The average company had more than 15% of users with unauthorized AI extensions in their browsers.

Nobody here is attacking the company. People use AI because it helps them work. But under a personal account the company has no contract for that data, no record of what was shared and no way to take it back.

The action: give employees an approved AI tool they sign in to with a company account. Then measure how much AI use on company devices still runs on personal accounts, and report that number until it falls.

FIR Risk INTEL-74 · SIGNALS 2026, Signal 05

#AIGovernance #ShadowAI #DataSecurity #CISO #RiskManagement
```

## X POST

AI use at work tripled in a year: 45% of employees, up from 15%. Two in three AI users sign in with a personal account, and source code is the data most often sent (Verizon DBIR 2026).

Give people an approved tool on a company account, then track personal-account use until it falls.

Full INTEL → FIR Risk INTEL-74

#AIGovernance #ShadowAI

---

## KEY FACT VISUAL

```yaml
kind: "bars"
bars:
  - {label: "A year earlier", value: 15, display: "15%"}
  - {label: "Latest", value: 45, display: "45%"}
caption: "Employees who use AI regularly on their work devices"
source: "Verizon DBIR 2026"
```

---

## SOURCE DATA

**Editorial Frame:**
Renumbered and rescheduled 12/8 (Bruce: INTEL numbers stay in date order; the three E99 INTELs go first). SIGNALS INTEL series, Signal 05, INTEL 1 of 3: prevalence. The DBIR 45% / 67% figures were held back from Signal 03 for this slot (11/20). Distinct from INTEL-26 (motive: convenience, fourfold rise, source code) and INTEL-41 (fake extensions, Microsoft data): this one is about whose account the use runs on. No assertion about what organizations do or don't do beyond Verizon's data.

**Fact-Check Notes (verified Dec 4, 2026 against reports/signals-2026/src/dbir2026.txt; page = PDF page):**
- DBIR 2026 p13: "67% percent of users are using non-corporate accounts on their corporate devices to access AI services, a slight decrease from the previous year. However, 45% of employees are now considered regular users of AI (authorized or not) on their corporate devices, up from 15% in the previous year. Shadow AI is now the third most common non-malicious insider action detected in our data loss prevention (DLP) dataset in 2025, a fourfold increase in percentage from the previous year." Same page: "The most common type submitted to external GenAI models was source code, followed by images and other types of structured data. In 3.2% of DLP policy violations, we even found research and technical documentation being uploaded".
- DBIR 2026 p60 ("DataGPT" section): "now 45% of employees are considered regular users of AI on their corporate devices, up from 15% that we reported last year"; footnote 79: "In our dataset, that means access to an AI platform at least once every 15 days."; "67% percent of users using non-corporate accounts on their corporate devices to access AI platforms"; footnote 80: "Last year, that percentage was 72%."; "these systems exist outside of the control of the organizations and can represent a significant risk for data leakage"; "the third most common non-malicious insider action detected in our DLP service datasets in 2025 (Figure 64), a fourfold increase from last year"; "the average company had more than 15% of users with unauthorized AI extensions installed on their browsers"; "the most common data submitted to external AI models was source code, by a large margin (Figure 65), followed by images and other types of structured data."
- DBIR 2026 p61: "In 3.2% of DLP events, we even found research and technical documentation being uploaded to untrusted and unauthorized AI systems"; "Just because there's a new toy to play with doesn't mean we should ignore decades of data governance and third-party risk management practices."
- The INTEL quotes the p13 wording for the 45% and 67% lines and the p60 wording for the rest. "Tripled" = 15% to 45%. "Two in three" = 67%.
- Convenience motive: INTEL-26 (DBIR 2026, 60% convenience vs 33% financial).
- SIGNALS board question quoted from the published report (Signal 05).

**FIR Risk Editorial Position:** "no contract, no record, no way to take it back," "whose account it runs on," and the key action are FIR's read. Verizon's CIS Controls list for this section (p61: secure configuration, account management, access control management) supports managing access but does not prescribe the specific action.
