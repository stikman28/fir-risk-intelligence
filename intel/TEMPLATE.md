# FIR Risk INTEL — [HEADLINE]

**Type:** `[THREAT ALERT | VULNERABILITY | SECTOR ALERT | TECHNIQUE | REGULATORY | TREND | FILING INTEL]`  
**Date:** [Month Day, Year]  
**Platform Source:** [CISA KEV | MITRE ATT&CK | CWE | CAPEC | SEC Filings | RSS Intelligence | Agent Discovery]

![FIR Risk INTEL-N key fact](images/intel-N-[slug].png)

---

## The INTEL

[1-2 short paragraphs — the core insight. Be specific. Include numbers, CVEs, technique IDs, or filing references where relevant.]

---

## Why It Matters

[1 paragraph — business impact. Who should care? What's the risk? Why now?]

---

## What To Do

→ **[Action 1]** — [Brief explanation]  
→ **[Action 2]** — [Brief explanation]  
→ **[Action 3]** — [Brief explanation]

---

## MITRE ATT&CK

| Technique | Name | Relevance |
|-----------|------|-----------|
| [T####] | [Name] | [How it applies] |

*(Include only if relevant to the INTEL)*

---

## Learn More

- [Related Link 1]
- [Related Link 2]

---

*Powered by [FIR Risk Platform](https://firrisk.com) — AI-driven threat intelligence for enterprise risk leaders.*

---

# LINKEDIN POST

```
[Ready-to-post LinkedIn content — 150-250 words, no tables, hook + insight + CTA]
```

---

## KEY FACT VISUAL

One objective, verifiable fact from this INTEL, drawn as a small graphic for the firrisk.ai card and the social posts.
Take the figure or list from the text above, never a new one. Run `python scripts/make_intel_visual.py intel/<file>.md` to draw the image.

```yaml
kind: "stat"            # "stat" (one big number) | "bars" (2-6 rows) | "steps" (2-5 short lines)
value: "[the number]"
caption: "[what the number counts]"
source: "[report name and year]"
```

---

# SOURCE DATA

**Platform Query:** `[The question/prompt used to surface this INTEL]`

**KB Sources:**
- [Source 1]
- [Source 2]

**Filing References:** *(if applicable)*
- [Company] [Form Type] [Date] — [Specific section/page]
