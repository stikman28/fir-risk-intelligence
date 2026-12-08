# FIR Risk INTEL-76 — No AI Lab Expects to Solve Prompt Injection. Limit What the Agent Can Do.

**Type:** `TECHNIQUE`
**Date:** December 23, 2026
**Platform Source:** FIR SIGNALS 2026, Signal 05 "Your own AI is the risk you control." (OpenAI, Anthropic, Google, OWASP, MITRE ATLAS)

![FIR Risk INTEL-76 key fact](images/intel-76-prompt-injection-wont-be-solved.png)

---

## The INTEL

**An AI agent reads text and acts on it, and some of that text is written by attackers. None of the three leading AI labs expects that problem to be fully solved. So the control that holds is the one you set: what each agent can read, and what it is allowed to do.**

Prompt injection means instructions hidden in a web page, email or document that an AI agent then follows. What the labs say about it:

- **OpenAI:** "Prompt injection, much like scams and social engineering on the web, is unlikely to ever be fully 'solved.'"
- **Anthropic:** improved safeguards cut the attack success rate against its best browser agent to 1.4% in its own testing, and it still says "a 1% attack success rate—while a significant improvement—still represents meaningful risk." Its conclusion: "No browser agent is immune to prompt injection."
- **Google:** filtering and training "can help reduce the risk of prompt injection, but not completely eliminate it."

Practitioners agree on the ranking. OWASP's 2026 Top 10 for LLM Applications lists prompt injection first. It adds a caution about the incident record: counted by public incidents alone, prompt injection "falls out of the top 10 entirely," which OWASP calls "a defense effect." Teams work hard to stop it, so fewer cases become public.

*Disclosure: FIR Risk uses AI models from several providers, including Anthropic.*

---

## Why It Matters

If the text an agent reads can't be made fully safe, the limit has to sit on the agent. OpenAI puts the design goal this way: defense "cannot rely only on filtering inputs. It also requires designing the system so that the impact of manipulation is constrained, even if some attacks succeed."

Two questions set that limit. What can the agent read? It can't leak what it can't reach. What is it allowed to do? It can't send, pay, change or delete without the permission to do so.

**Our read:** this is why the SIGNALS board question for Signal 05 ends the way it does. A good answer "names an owner who can say what each agent can read, and what it is allowed to do." An owner who can't answer both has an agent whose worst case nobody has looked at.

Earlier INTELs cover the steps around this one: build the list of agents ([INTEL-46](/intel/intel-46-know-your-agents/)), check the three risky capabilities together ([INTEL-47](/intel/intel-47-the-rule-of-two/)), and make human approvals real ([INTEL-48](/intel/intel-48-the-approval-has-to-be-real/)).

---

## What To Do — One Key Action

**For each AI agent, have its owner write down two things: what it can read and what it is allowed to do. Then remove any access it doesn't need for its task.**

---

## MITRE ATT&CK

**MITRE ATLAS** (attacks on AI systems, v2026.11)

- **AML.T0051 — LLM Prompt Injection:** prompts crafted to make the model "ignore aspects of its original instructions and follow the adversary's instructions instead."
- **AML.T0051.001 — Indirect:** instructions injected "via a separate data channel that the LLM or AI agent ingests, such as text or multimedia pulled from documents, emails, databases or websites."
- ATLAS mitigations listed in SIGNALS: **AML.M0019 Control Access to AI Models and Data in Production** · **AML.M0020 Generative AI Guardrails** · **AML.M0033 Input and Output Validation for AI Agent Components** · **AML.M0024 AI Telemetry Logging and Monitoring**
- For agents that act: **AML.M0027 Manage User-Delegated AI Agent Access** ("the agent should not automatically receive every permission available to that user") · **AML.M0030 Restrict AI Agent Tool Invocation on Untrusted Data**

---

## Learn More

- [FIR SIGNALS 2026](/reports/signals-2026/) — Signal 05, with the board question and the MITRE ATT&CK and ATLAS appendix
- [FIR Risk Tuesday E95 — The Labs Agree](/tuesday/e95-the-labs-agree/) — Full analysis, with all three labs' statements and sources
- [Designing AI agents to resist prompt injection (OpenAI)](https://openai.com/index/designing-agents-to-resist-prompt-injection/) — Primary source
- [Mitigating prompt injections in browser use (Anthropic)](https://www.anthropic.com/research/prompt-injection-defenses) — Primary source
- [Google's Approach for Secure AI Agents (Google)](https://research.google/pubs/an-introduction-to-googles-approach-for-secure-ai-agents/) — Primary source
- [OWASP Top 10 for LLM Applications 2026](https://genai.owasp.org/resource/owasp-genai-llm-top-10-2026/) — Independent risk ranking
- [MITRE ATLAS](https://atlas.mitre.org/) — Adversarial threat landscape for AI systems

---

*Powered by [FIR Risk Platform](https://firrisk.ai/platform/) — AI-driven threat intelligence for enterprise risk leaders.*

---

## LINKEDIN POST

```
None of the three leading AI labs expects prompt injection to be fully solved.

Prompt injection means instructions hidden in a web page, email or document that an AI agent then follows.

OpenAI: it "is unlikely to ever be fully 'solved.'"

Anthropic: "No browser agent is immune to prompt injection." Even at a 1% attack success rate, it says the risk is still meaningful.

Google: filtering and training "can help reduce the risk of prompt injection, but not completely eliminate it."

If the text an agent reads can't be made fully safe, the limit has to sit on the agent. It can't leak what it can't reach. It can't send, pay, change or delete without the permission to do so.

The action: for each AI agent, have its owner write down two things: what it can read and what it is allowed to do. Then remove any access it doesn't need for its task.

Disclosure: FIR Risk uses AI models from several providers, including Anthropic.

FIR Risk INTEL-76 · SIGNALS 2026, Signal 05

#AISecurity #AgenticAI #PromptInjection #CISO #RiskManagement
```

## X POST

OpenAI, Anthropic and Google all say prompt injection can't be fully solved. So the limit has to sit on the agent.

For each AI agent, have its owner write down what it can read and what it is allowed to do. Remove the rest.

Full INTEL → FIR Risk INTEL-76

#AISecurity #AgenticAI

---

## KEY FACT VISUAL

```yaml
kind: "stat"
value: "0 of 3"
caption: "Leading AI labs that expect prompt injection to be fully solved"
source: "OpenAI, Anthropic and Google guidance, 2025–2026"
```

---

## SOURCE DATA

**Editorial Frame:**
Renumbered and rescheduled 12/8 (Bruce: INTEL numbers stay in date order; the three E99 INTELs go first). SIGNALS INTEL series, Signal 05, INTEL 3 of 3: the attack side of your own AI, and the close of the SIGNALS series. Builds on SIGNALS' "None of the three leading AI labs expects prompt injection to be fully solved" and the Signal 05 good-answer line. Distinct from INTEL-46 (inventory), INTEL-47 (Rule of Two), INTEL-48 (approvals): this one is the two-question limit on each agent. Anthropic is quoted, so the disclosure line is included in the body and the LinkedIn post, and the piece needs Bruce's double-check.

**Fact-Check Notes (quotes carried from E95's verified source notes, newsletters/2026-10-27-the-labs-agree.md, checked there Oct 25, 2026; not re-fetched Dec 4):**
- OpenAI, *Continuously hardening ChatGPT Atlas against prompt injection* (December 22, 2025): "Prompt injection, much like scams and social engineering on the web, is unlikely to ever be fully 'solved'".
- OpenAI, *Designing AI agents to resist prompt injection* (March 11, 2026): "cannot rely only on filtering inputs. It also requires designing the system so that the impact of manipulation is constrained, even if some attacks succeed".
- Anthropic, *Mitigating prompt injections in browser use* (November 24, 2025): Opus 4.5 with improved safeguards 1.4% attack success in internal testing; "A 1% attack success rate—while a significant improvement—still represents meaningful risk"; "No browser agent is immune to prompt injection."
- Google Cloud, *Cloud CISO Perspectives: How Google secures AI agents* (June 12, 2025): "model-based input filtering coupled with adversarial training and other techniques can help reduce the risk of prompt injection, but not completely eliminate it". The INTEL shortens the lead-in to "filtering and training", as E95 did.
- OWASP Top 10 for LLM Applications 2026: LLM01 Prompt Injection; on the raw incident record it "falls out of the top 10 entirely"; "That gap is a defense effect."
- SIGNALS 2026, Signal 05: "None of the three leading AI labs expects prompt injection to be fully solved"; good answer: "names an owner who can say what each agent can read, and what it is allowed to do."

**MITRE ATLAS (v2026.11, released Nov 27, 2026; dist/v6/ATLAS-2026.11.yaml, checked Dec 4):**
- AML.T0051 LLM Prompt Injection: "These "prompt injections" are often designed to cause the model to ignore aspects of its original instructions and follow the adversary's instructions instead."
- AML.T0051.001 Indirect: "An adversary may inject prompts indirectly via a separate data channel that the LLM or AI agent ingests, such as text or multimedia pulled from documents, emails, databases or websites."
- Mitigations linked to AML.T0051 by ATLAS relationships ("mitigates"): M0008, M0019, M0020, M0021, M0022, M0024, M0033, M0035. The four shown are the ones in the SIGNALS appendix. M0027 and M0030 are agent-access mitigations (used in INTEL-71); ATLAS does not link them to T0051 directly, so they are listed separately as "for agents that act."
- AML.M0027: "the agent should not automatically receive every permission available to that user."

**FIR Risk Editorial Position:** "the limit has to sit on the agent," the two questions, "an agent whose worst case nobody has looked at," and the key action are FIR's read. The labs recommend constraining agent authority (OpenAI: "Constrain authority to the task at hand"); the two-item write-down is our wording.
