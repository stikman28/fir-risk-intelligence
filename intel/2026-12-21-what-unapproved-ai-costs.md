# FIR Risk INTEL-75 — What Unapproved AI Adds to a Breach: $670,000

**Type:** `TREND`
**Date:** December 21, 2026
**Platform Source:** FIR SIGNALS 2026, Signal 05 "Your own AI is the risk you control." (IBM Cost of a Data Breach 2025)

![FIR Risk INTEL-75 key fact](images/intel-75-what-unapproved-ai-costs.png)

---

## The INTEL

**INTEL-74 showed how much AI use runs outside company control. IBM put a price on it: at organizations with high levels of unapproved AI, a breach cost about $670,000 more. One in five breached organizations traced a breach to it.**

What IBM's Cost of a Data Breach Report 2025 found, from 600 organizations breached between March 2024 and February 2025:

- **One in five.** "20% said they suffered a breach due to security incidents involving shadow AI." IBM defines shadow AI as "the use of AI without employer approval or oversight."
- **The added cost.** "For organizations with high levels of shadow AI, those breaches added USD 670,000 to the average breach price tag compared to those that had low levels of shadow AI or none."
- **More sensitive data.** These incidents "resulted in more personal identifiable information (65%) and intellectual property (40%) data being compromised."
- **Many can't say.** "A further 11% of breached organizations were unsure if they experienced a shadow AI incident."
- **Few check.** 63% of breached organizations "either don't have an AI governance policy or are still developing one." Among those that do have a policy, "only a minority (34%) perform regular audits for unsanctioned AI."

IBM's summary: "The swift rise of shadow AI has displaced security skills shortages as one of the top three costly breach factors tracked by this report."

---

## Why It Matters

The cost comes from what the company doesn't know. IBM found the data in these incidents was most often spread across several environments, "revealing just one unmonitored AI system can lead to widespread exposure." A tool nobody approved is a tool nobody is watching, so the breach is found later and reaches further.

A policy is only the start. IBM's figures show most breached organizations had no finished policy, and most of those with a policy did not regularly check whether it was followed.

**Our read:** a regular check for unapproved AI is the cheapest control in this picture, because it turns an unknown into a list someone can act on. A caution on the number: it comes from one study of organizations that had already been breached, in the year to February 2025. Verizon's 2026 data ([INTEL-74](/intel/intel-74-ai-use-tripled/)) shows the use has grown sharply since then.

---

## What To Do — One Key Action

**Ask when the company last checked for AI tools in use without approval, and what it found. If the answer is never, schedule the first check this quarter and repeat it on a set schedule.**

---

## MITRE ATT&CK

- **Not technique-specific.** This INTEL is about the cost of AI use the company hasn't approved, not a single attack technique.
- IBM also reports that among organizations with a breach involving their AI models or applications, "almost all (97%) lacked proper AI access controls." MITRE ATLAS lists the matching mitigation: **AML.M0019 Control Access to AI Models and Data in Production**.

---

## Learn More

- [FIR SIGNALS 2026](/reports/signals-2026/) — Signal 05, with the board question and the appendix for security teams
- [IBM Cost of a Data Breach Report 2025](https://www.ibm.com/reports/data-breach) — Primary source
- [FIR Risk INTEL-74 — AI Use at Work Tripled](/intel/intel-74-ai-use-tripled/) — How much AI use runs on personal accounts
- [FIR Risk Tuesday E66 — The AI Oversight Gap](/tuesday/e66-ai-oversight-gap/) — Our full read of the IBM report

---

*Powered by [FIR Risk Platform](https://firrisk.ai/platform/) — AI-driven threat intelligence for enterprise risk leaders.*

---

## LINKEDIN POST

```
What unapproved AI adds to a breach: about $670,000.

IBM's Cost of a Data Breach Report 2025 studied 600 breached organizations:

20% said they suffered a breach due to security incidents involving shadow AI, meaning AI used without employer approval or oversight.

At organizations with high levels of it, those breaches cost USD 670,000 more than at those with little or none.

A further 11% were unsure whether they had such an incident.

63% either had no AI governance policy or were still developing one. Among those with a policy, only 34% perform regular audits for unsanctioned AI.

The cost comes from what the company doesn't know. A tool nobody approved is a tool nobody is watching.

The action: ask when the company last checked for AI tools in use without approval, and what it found. If the answer is never, schedule the first check this quarter and repeat it on a set schedule.

FIR Risk INTEL-75 · SIGNALS 2026, Signal 05

#AIGovernance #ShadowAI #DataBreach #CISO #RiskManagement
```

## X POST

IBM: breaches at organizations with high levels of unapproved AI cost about $670,000 more. 1 in 5 breached organizations traced a breach to it, and only 34% of those with an AI policy audit for it.

Ask when your company last checked for unapproved AI, and what it found.

Full INTEL → FIR Risk INTEL-75

#AIGovernance #ShadowAI

---

## KEY FACT VISUAL

```yaml
kind: "stat"
value: "+$670K"
caption: "Added to the average breach cost at organizations with high levels of unapproved AI"
source: "IBM Cost of a Data Breach Report 2025"
```

---

## SOURCE DATA

**Editorial Frame:**
Renumbered and rescheduled 12/8 (Bruce: INTEL numbers stay in date order; the three E99 INTELs go first). SIGNALS INTEL series, Signal 05, INTEL 2 of 3: cost. Uses the IBM figure SIGNALS cites for Signal 05. IBM's report is the 2025 edition (data to February 2025); the INTEL says so and points to the 2026 Verizon data for growth since. "Unapproved AI" is our plain wording for IBM's "shadow AI" / "unsanctioned AI"; quotes keep IBM's terms.

**Fact-Check Notes (verified Dec 4, 2026 against reports/signals-2026/src/ibmcodb2025.txt; page = PDF page):**
- IBM CODB 2025 p3: research "studied 600 organizations impacted by data breaches between March 2024 and February 2025"; "shadow AI—the use of AI without employer approval or oversight"; "97% of AI-related security breaches involved AI systems that lacked proper access controls."
- p4 (Key findings, "USD 670K — Added breach cost for shadow AI"): "Among the organizations studied this year, 20% said they suffered a breach due to security incidents involving shadow AI. For organizations with high levels of shadow AI, those breaches added USD 670,000 to the average breach price tag compared to those that had low levels of shadow AI or none. These incidents also resulted in more personal identifiable information (65%) and intellectual property (40%) data being compromised. And that data was most often stored across multiple environments, revealing just one unmonitored AI system can lead to widespread exposure. The swift rise of shadow AI has displaced security skills shortages as one of the top three costly breach factors tracked by this report."
- p4 ("63% — Share of organizations that lack AI governance policies"): "A majority of breached organizations (63%) either don't have an AI governance policy or are still developing one. Even when they have a policy, less than half have an approval process for AI deployments, and 61% lack AI governance technologies. Among organizations that have governance polices in place, only a minority (34%) perform regular audits for unsanctioned AI." (IBM's text has the typo "polices"; the INTEL quotes only the clause after it.)
- p4 ("97%"): "On average, 13% of organizations reported breaches that involved their AI models or applications. However, among those that did, almost all (97%) lacked proper AI access controls."
- p16: "Security incidents involving shadow AI accounted for 20% of breaches, which is 7 percentage points higher than those security incidents involving sanctioned AI. A further 11% of breached organizations were unsure if they experienced a shadow AI incident."
- The 65% and 40% figures are shares of shadow-AI incidents in which that data type was compromised (p16, Figure 24: customer PII 65%, intellectual property 40%).
- SIGNALS states the figure as "Unsanctioned AI added about $670,000 to a breach's cost" (IBM p4).

**MITRE ATLAS (v2026.11, dist/v6/ATLAS-2026.11.yaml, checked Dec 4):** AML.M0019 Control Access to AI Models and Data in Production: "Require users to verify their identities before accessing a production model. Require authentication for API endpoints and monitor production model queries". Listed in the SIGNALS appendix for Signal 05.

**FIR Risk Editorial Position:** "the cost comes from what the company doesn't know," "a tool nobody approved is a tool nobody is watching," "the cheapest control," and the key action are FIR's read. IBM does not state why shadow-AI breaches cost more beyond the data-spread observation quoted.
