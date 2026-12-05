# FIR Risk INTEL-69 — When Attackers Own Your Identity System, Recovery Takes Weeks

**Type:** `TECHNIQUE`
**Date:** December 9, 2026
**Platform Source:** FIR SIGNALS 2026, Signal 04 "Recovery time sets the bill." (Mandiant M-Trends 2026)

![FIR Risk INTEL-69 key fact](images/intel-69-when-attackers-own-identity.png)

---

## The INTEL

**When attackers take over your identity system, you can't simply reset passwords. Mandiant says the attacker "possesses the cryptographic keys necessary to complete the reset." Recovery can then mean building a new identity system from scratch, while you run the crisis without your own email.**

What the sources show:

- **Identity first.** In many of the ransomware cases Mandiant investigated in 2025, attackers exploited misconfigured certificate templates in Active Directory "to issue certificates and create or impersonate admin accounts." Those accounts "weren't subject to multi-factor authentication."
- **Locked out of your own emergency accounts.** Attackers set up tasks "which forced password changes for privileged administrative accounts. This combination of actions locked defenders out of their own emergency accounts during a crisis."
- **The outage you cause yourself.** Attackers often seize admin control "within hours of initial access," which "often forces defenders to preemptively disconnect their own Identity Providers (IdP) to halt the spread, effectively triggering a self-inflicted business outage."
- **Rebuilding from scratch.** When identity is fully compromised, recovery can require a "Greenfield" rebuild: a new, trusted Active Directory forest built "while operations remain impacted." Mandiant: "restoration timelines stretch from days to weeks."
- **No email during the crisis.** If the identity provider also controls corporate email and collaboration tools, "defenders lose their primary means of coordination," and must use "out-of-band communications or risk leaking sensitive information to an attacker."

---

## Why It Matters

Signal 04 says the cost of an attack is set by how long you're down. An identity rebuild is one of the clearest ways a recovery stretches from days to weeks, and that week is expensive: in the economic model behind INTEL-33, taking almost two weeks to restore did about ten times the damage of restoring within one.

A recovery plan that assumes the team can log in, send email and reset accounts won't work in these cases.

**Our read:** identity is part of the recovery plan, not just the security plan. If your plan depends on systems the attacker may own, the plan needs a version that works without them.

---

## What To Do — One Key Action

**Rehearse an incident in which your identity provider and corporate email are unavailable: how the response team communicates, which emergency (break-glass) admin accounts still work, and how you would rebuild identity if you had to.**

---

## MITRE ATT&CK

- **T1078 — Valid Accounts** (17.0% of Mandiant's 2025 investigations): attackers operating as legitimate users and admins
- **T1649 — Steal or Forge Authentication Certificates** (0.2%): the certificate-template abuse described above
- **T1531 — Account Access Removal** (1.2%): forced password changes that lock defenders out
- MITRE mitigations listed in SIGNALS: M1018 User Account Management · M1053 Data Backup

**MITRE ATLAS** (attacks on AI systems, v2026.11)

- **AML.T0012 — Valid Accounts** applies to AI systems too. AI agents and service accounts that act on your behalf hold identities of their own. An identity rebuild has to cover them, and ATLAS mitigation **AML.M0026 Manage AI Agent Service Access** asks that each agent be limited to "explicitly authorized workflows." (FIR mapping)

---

## Learn More

- [FIR SIGNALS 2026](/reports/signals-2026/) — Signal 04, plus the MITRE ATT&CK appendix in the PDF
- [Mandiant M-Trends 2026](https://cloud.google.com/security/resources/m-trends) — Primary source ("Ransomware is Now a Resilience Problem")
- [FIR Risk INTEL-33 — The Cost of Week Two](/intel/intel-33-the-cost-of-week-two/) — why a second week down costs so much more
- [FIR Risk INTEL-68 — Victims Stopped Paying. Now Ransomware Targets Recovery.](/intel/intel-68-victims-stopped-paying/) — backups as the attacker's last target

---

*Powered by [FIR Risk Platform](https://firrisk.ai/platform/) — AI-driven threat intelligence for enterprise risk leaders.*

---

## LINKEDIN POST

```
When attackers own your identity system, recovery takes weeks.

When attackers take over your identity system, you can't just reset passwords. Mandiant: the attacker "possesses the cryptographic keys necessary to complete the reset."

What Mandiant saw in 2025 ransomware cases:
→ Admin accounts created through misconfigured certificate templates, with no MFA
→ Forced password changes that "locked defenders out of their own emergency accounts during a crisis"
→ Defenders disconnecting their own identity provider to stop the spread: "a self-inflicted business outage"
→ Full rebuilds of the identity system, with timelines that "stretch from days to weeks"
→ No corporate email, so the response runs on "out-of-band communications"

The cost of an attack is set by how long you're down. An identity rebuild is how days become weeks.

The action: rehearse an incident in which your identity provider and corporate email are unavailable. How does the team communicate, which break-glass accounts still work, and how would you rebuild identity?

FIR Risk INTEL-69 · SIGNALS 2026, Signal 04

#CyberResilience #IdentitySecurity #IncidentResponse #CISO #RiskManagement
```

## X POST

When attackers own your identity system, you can't reset your way out. Mandiant has seen recoveries need a full identity rebuild, "from days to weeks," with no corporate email.

Rehearse an incident without your identity provider and email.

Full INTEL → FIR Risk INTEL-69

#CyberResilience #IdentitySecurity

---

## KEY FACT VISUAL

```yaml
kind: "stat"
value: "Days → weeks"
caption: "How far recovery stretches when attackers own the identity system"
source: "Mandiant M-Trends 2026"
```

---

## SOURCE DATA

**Editorial Frame:**
SIGNALS INTEL series, Signal 04, INTEL 2 of 3: the finding from Mandiant's special report that makes recovery time long. Links to INTEL-33 for the cost curve rather than repeating its figures beyond "about ten times". Distinct from INTEL-68 (backups) and INTEL-70 (AI agents).

**Fact-Check Notes (verified Nov 30, 2026 against M-Trends 2026 source text; page = printed page):**
- p61 ("The Identity Core"): "In many of the ransomware incidents which Mandiant investigated in 2025, attackers exploited misconfigured Active Directory (AD) Certificate Services templates to issue certificates and create or impersonate admin accounts. These attacker-controlled accounts weren't subject to multi-factor authentication (MFA)"; "scheduled tasks which forced password changes for privileged administrative accounts. This combination of actions locked defenders out of their own emergency accounts during a crisis."
- p61 (intro): "frequently seizing administrative control within hours of initial access. The velocity of these intrusions often forces defenders to preemptively disconnect their own Identity Providers (IdP) to halt the spread, effectively triggering a self-inflicted business outage to prevent total compromise."
- p63 ("Where Recovery Can Fail — Identity"): "Defenders cannot simply reset passwords because the attacker possesses the cryptographic keys necessary to complete the reset. This can often force a "Greenfield" recovery during which a new, trusted AD forest is created while operations remain impacted in the production environment"; "restoration timelines stretch from days to weeks"; "defenders lose their primary means of coordination during response activity. As a result, they are forced to rely on out-of-band communications or risk leaking sensitive information to an attacker".
- INTEL-33 / Securing Nations: 1.4% vs 13.7% of monthly GDP, "about ten times" (SIGNALS Signal 04 wording).
- ATT&CK frequencies, M-Trends 2026 appendix: T1078 17.0% (p86), T1649 0.2% (p88), T1531 1.2% (p101). SIGNALS appendix p17 mitigations M1018, M1053.

**MITRE ATLAS (v2026.11, checked Nov 30):** AML.T0012 Valid Accounts; AML.M0026 Manage AI Agent Service Access, quoted ("Limit service AI agents--agents using independently assigned service or workload permissions--to explicitly authorized workflows"). The link between identity rebuild and agent identities is FIR's mapping.

**FIR Risk Editorial Position:** No claim about how many recovery plans assume working identity (no source); framed as what a plan needs to cover; "identity is part of the recovery plan" and the action are FIR's read.
