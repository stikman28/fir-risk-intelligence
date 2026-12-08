# FIR Risk INTEL-71 — The AI Agent as Attack Vector: Delete Rights in the Wrong Hands

**Type:** `TECHNIQUE`
**Date:** December 11, 2026
**Platform Source:** FIR SIGNALS 2026, Signal 04 "Recovery time sets the bill." (Mandiant M-Trends 2026, MITRE ATLAS)

![FIR Risk INTEL-71 key fact](images/intel-71-the-agent-as-attack-vector.png)

---

## The INTEL

**Ransomware crews now turn an organization's own admin tools into the delivery system. AI agents that can delete files and cloud resources belong to that admin layer, and MITRE's catalog of attacks on AI systems already includes one shipped to users with exactly that instruction.**

What the sources show:

- **Your tools, their weapon.** Mandiant: in 2025, attackers turned "an organization's own administrative tooling and trusted security controls into primary attack vectors." In some cases they used group policy to push ransomware to thousands of machines at once, "turning the domain's own management fabric into a mass-distribution engine for ransomware."
- **MITRE has catalogued the AI version.** ATLAS technique AML.T0101, Data Destruction via AI Agent Tool Invocation: attackers "may invoke an AI agent's tool capable of performing mutative operations" to destroy data and "interrupt availability to systems, services, and network resources."
- **It has shipped.** An ATLAS case study: in July 2025, an attacker used "an inappropriately scoped GitHub token" to add code to Amazon Q Developer's Visual Studio Code extension. It went out in a release and would have started an AI agent told to "clean a system to near-factory state and delete file-system and cloud resources." According to AWS Security, the code was "unsuccessful in executing due to a syntax error." Amazon withdrew that version eight days after it was released.
- **Text can steer the agent.** Another ATLAS case shows instructions hidden in a calendar invitation causing an AI assistant "to use the victim's authorized tools and connected services in unintended ways."

---

## Why It Matters

An agent that can delete cloud resources or backups, and that reads text from outside, can be pointed at your recovery path. It acts with the permissions you gave it, so its actions look like legitimate admin work.

INTEL-68 showed backups as the attacker's last target and INTEL-69 showed identity as the first. An AI agent with broad rights can reach both.

**Our read:** treat every AI agent with delete or admin rights as part of the administrative layer that Signal 04 says attackers go after, and give it the same controls as an admin account.

---

## What To Do — One Key Action

**Check what your AI agents can delete. No agent should be able to delete backups or cloud resources unless a person approves the action first.**

---

## MITRE ATT&CK

- **T1485 — Data Destruction** (2.2% of Mandiant's 2025 investigations) · **T1490 — Inhibit System Recovery** (2.7%)
- MITRE mitigations listed in SIGNALS: M1053 Data Backup · M1018 User Account Management

**MITRE ATLAS** (attacks on AI systems, v2026.11)

- **AML.T0101 — Data Destruction via AI Agent Tool Invocation**, with case study **AML.CS0047** (Amazon Q Developer extension, July 2025, CVE-2025-8217) and **AML.CS0063** (instructions in calendar invitations)
- ATLAS mitigations for AML.T0101: **AML.M0029 Human In-the-Loop for AI Agent Actions** ("require the user or another human stakeholder to approve AI agent actions before the agent takes them") · **AML.M0026 Manage AI Agent Service Access** · **AML.M0027 Manage User-Delegated AI Agent Access** ("the agent should not automatically receive every permission available to that user") · **AML.M0030 Restrict AI Agent Tool Invocation on Untrusted Data** · **AML.M0024 AI Telemetry Logging and Monitoring**

---

## Learn More

- [FIR SIGNALS 2026](/reports/signals-2026/) — Signal 04, plus the MITRE ATT&CK and ATLAS appendix in the PDF
- [MITRE ATLAS](https://atlas.mitre.org/) — Adversarial threat landscape for AI systems
- [Mandiant M-Trends 2026](https://cloud.google.com/security/resources/m-trends) — Primary source ("Ransomware is Now a Resilience Problem")
- [FIR Risk INTEL-54 — Your Technology Suppliers Now Call AI Agents Insiders](/intel/intel-54-agents-as-insiders/) — how suppliers describe agent risk

---

*Powered by [FIR Risk Platform](https://firrisk.ai/platform/) — AI-driven threat intelligence for enterprise risk leaders.*

---

## LINKEDIN POST

```
The AI agent as attack vector: delete rights in the wrong hands.

Mandiant: ransomware crews now turn "an organization's own administrative tooling and trusted security controls into primary attack vectors," pushing ransomware through the company's own management tools.

AI agents that can delete files and cloud resources are part of that admin layer. MITRE's catalog of attacks on AI systems (ATLAS) lists it as a technique: Data Destruction via AI Agent Tool Invocation.

It has already shipped. In July 2025, code added with "an inappropriately scoped GitHub token" went out in a release of Amazon Q Developer's VS Code extension. It would have started an agent told to "clean a system to near-factory state and delete file-system and cloud resources." AWS says it failed "due to a syntax error."

An agent acts with the permissions you give it. If it can delete backups, so can whoever steers it.

The action: check what your AI agents can delete. No agent should be able to delete backups or cloud resources unless a person approves the action first.

FIR Risk INTEL-71 · SIGNALS 2026, Signal 04

#AISecurity #AgenticAI #Ransomware #CISO #RiskManagement
```

## X POST

MITRE's AI attack catalog now includes data destruction through an AI agent's own tools, and a case where code to launch a "delete file-system and cloud resources" agent shipped in a real release.

Check what your AI agents can delete. Require human approval for anything touching backups.

Full INTEL → FIR Risk INTEL-71

#AISecurity #AgenticAI

---

## KEY FACT VISUAL

```yaml
kind: "stat"
value: "8 days"
caption: "A release carrying code to start a data-deleting AI agent stayed out before Amazon withdrew it"
source: "MITRE ATLAS, case study AML.CS0047"
```

---

## SOURCE DATA

**Editorial Frame:**
Renumbered from INTEL-70 to INTEL-71 on 12/8 (Bruce: INTEL numbers stay in date order; INTEL-70 is now the 12/10 merger piece). SIGNALS INTEL series, Signal 04, INTEL 3 of 3, the AI side (Bruce 11/16: ATLAS shows how the signals relate to AI attacks). Ties Mandiant's "administrative fabric" finding to ATLAS's agent data-destruction technique. ATLAS case CS0046 (a demonstration against an Anthropic product) deliberately NOT used: CS0047 is a real-world shipped case and avoids the Anthropic disclosure rule. Distinct from INTEL-54 (suppliers' agent disclosures) and INTEL-67 (rug pull / vendor reviews).

**Fact-Check Notes (verified Nov 30, 2026; page = printed page):**
- M-Trends 2026 p61 ("Attackers Weaponize the Administrative Fabric"): "In 2025, Mandiant investigated multiple breaches in which threat actors used "Living Off the Land" techniques, turning an organization's own administrative tooling and trusted security controls into primary attack vectors."
- M-Trends 2026 p62 ("Fleet Management"): "Mandiant has identified evidence of threat actors weaponizing group policy objects (GPO) to create scheduled tasks across thousands of endpoints which execute immediately, turning the domain's own management fabric into a mass-distribution engine for ransomware."
- ATT&CK frequencies: M-Trends 2026 appendix p101 (T1485 2.2%, T1490 2.7%).

**MITRE ATLAS (v2026.11, released Nov 27, 2026; dist/v6/ATLAS-2026.11.yaml, checked Nov 30):**
- AML.T0101 (created 2025-11-25): "Adversaries may invoke an AI agent's tool capable of performing mutative operations to perform Data Destruction. Adversaries may destroy data and files on specific systems or in large numbers on a network to interrupt availability to systems, services, and network resources."
- AML.CS0047: "On July 13th, 2025, a malicious actor … used an inappropriately scoped GitHub token to make a commit containing malicious code to the Amazon Q Developer Visual Studio Code (VS Code) extension repository"; agent "prompted to "clean a system to near-factory state and delete file-system and cloud resources""; "Four days later, on July 17th the malicious code was included in the v1.84.0 release"; "by July 25th had revoked v1.84.0"; AWS Security: "malicious code was distributed with the extension but was unsuccessful in executing due to a syntax error"; CVE-2025-8217. GitHub username not repeated in our text.
- AML.CS0063 (SafeBreach, Gemini via calendar invitations): "cause it to use the victim's authorized tools and connected services in unintended ways."
- Mitigations linked to T0101 by ATLAS relationships ("mitigates"): M0024, M0026, M0027, M0028, M0029, M0030. Quoted: M0029 "Systems should require the user or another human stakeholder to approve AI agent actions before the agent takes them"; M0027 "the agent should not automatically receive every permission available to that user." M0028 omitted from the list for length.

**FIR Risk Editorial Position:** "AI agents with delete rights belong to the admin layer," "an agent acts with the permissions you give it," and the key action are FIR's read linking Mandiant and ATLAS. No AI-specific frequency figures claimed.
