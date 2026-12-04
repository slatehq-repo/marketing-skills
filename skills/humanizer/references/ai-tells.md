# AI tells: the catalogue

Read this during step 3 and whenever you're unsure whether something is a tell. Each pattern lists the signs, why it reads as generated, the fix, and a before and after. All examples are invented for this catalogue; company names are fictional and numbers are examples.

**Strength.** *Strong* patterns justify an edit on one sighting. *Weak alone* patterns are common in careful human writing; act only when a second, different tell appears in the same paragraph, or when the pattern repeats across the piece.

**Where the facts come from.** Several fixes need a specific detail. When an example shows "Facts available", that's material from the brief, the product pages or the author. When no fact exists, the fix is a plainer, smaller sentence or a `[NEEDS INPUT]` flag, never an invented detail.

Why these patterns exist: a language model picks the continuation that fits the most readers and topics, so its defaults are balanced, emphatic and general. A person writes for one reader about one thing, so their choices are uneven and specific. Every pattern below is a default choice where a specific one belonged.

---

## A. Staging instead of stating

The sentence performs importance instead of adding information. These are the most reliable tells in current model prose.

### A1. "Not X, but Y" contrasts (strong)

**Signs:** "It's not just X, it's Y." "This isn't about X. It's about Y." "Not only X, but Y." "X rather than Y" where nobody proposed X. Clipped negative tails: "…, no spreadsheets required." "…, zero guesswork."
**Why it reads as generated:** the negative half names something no one claimed, so the positive half sounds bigger. It adds weight, not information.
**Fix:** state the positive claim directly. Keep a contrast only when the negative half corrects a belief the reader really holds, and then give the evidence.

> Before: Attribution isn't just a reporting problem. It's a trust problem.
> After: When attribution is unreliable, sales and marketing stop trusting each other's reports.

> Before: Reports refresh every morning, no manual exports.
> After: Reports refresh every morning, so nobody exports them by hand.

> Keep: Pipeline coverage is not forecast accuracy: a quarter can start with four times its target in pipeline and still miss. (The reader likely believes the opposite; the contrast carries the point.)

### A2. One-line closers and dramatic fragments (strong)

**Signs:** a one-sentence paragraph that restates the one above. "That's the real win." "Let that sink in." "And that changes everything." "Simple as that." A row of fragments: "Fast. Reliable. Yours." The same closing move after every section. A line after an example that names its lesson: "The lesson? Consistency wins."
**Why it reads as generated:** it asks the reader to pause on a point instead of adding to it.
**Fix:** cut a closer that repeats. Keep a short sentence only when it adds a new fact or consequence. Merge fragments into one sentence with a real claim.

> Before: We cut onboarding from three weeks to four days. Four days. That's the difference between a pilot and a rollout.
> After: We cut onboarding from three weeks to four days, fast enough for a pilot to become a full rollout.

> Before: Our customers stopped chasing invoices. They stopped reconciling by hand. They started closing the books on time. That's the power of automation.
> After: Customers stopped chasing invoices and reconciling by hand, and started closing the books on time.

### A3. Sayings that sound deep (strong)

**Signs:** "At its core…", "The real question is…", "What really matters is…", "Fundamentally…", "X is the new Y", "X is the currency of Y", "X is a mirror, not a tool", "the language of trust".
**Why it reads as generated:** an ordinary point is dressed as an insight; the dressing carries no detail.
**Fix:** write the specific claim the saying stands for. If you don't know it, ask.

> Before: At its core, retention is the new acquisition. Trust is the currency of modern SaaS.
> After: Retention deserves as much of the budget as acquisition. [NEEDS INPUT: our net revenue retention, to make the case]

### A4. Announced points and self-answered questions (strong)

**Signs:** "Let's dive in." "Here's the thing." "Here's what you need to know." "The best part?" "The kicker?" "Spoiler:" "Honestly?" "But here's where it gets interesting." "So what's the secret? It's simpler than you think." "The result? A 30% drop."
**Why it reads as generated:** it builds suspense for a routine point and delays the point itself.
**Fix:** delete the run-up and say the thing.

> Before: So what's the secret? It's simpler than you think. Here's the thing: most teams never open their search terms report.
> After: Most teams never open their search terms report.

> Before: The result? Wasted spend dropped by a third.
> After: Wasted spend dropped by a third.

### A5. Arguing with no one (strong)

**Signs:** "Don't get me wrong…", "This isn't to say…", "To be clear…", "I'm not saying X…", "Some might argue… but", "Now, you might be thinking…".
**Why it reads as generated:** it answers an objection that appears nowhere, usually a leftover from the model hedging its own claim.
**Fix:** cut the defence and keep the claim. Real objection handling, where the audience actually raises the objection, stays.

> Before: Don't get me wrong, brand awareness matters. This isn't to say you should stop running top-of-funnel campaigns. But pipeline is what the board asks about.
> After: Brand campaigns still matter, but pipeline is what the board asks about.

### A6. Rejecting an alternative nobody proposed (strong when repeated)

**Signs:** "You could spend hours doing X. Or you could…", "A tempting approach would be…", "Instead of X, try Y" where X isn't something the reader does.
**Fix:** state the real option. If the reader genuinely does X today, the contrast is fair; keep it and make X accurate.

> Before: You could spend hours copying rows into a spreadsheet. Or you could let the integration do it for you.
> After: The integration copies the rows into your warehouse every hour.

---

## B. Rhythm by rule

Devices applied everywhere instead of where the meaning needs them.

### B1. Forced groups of three (strong when stacked)

**Signs:** triple adjectives ("clear, concise and actionable"), triple benefits ("save time, cut costs and drive growth"), three examples where one does the job, two triplets in one sentence.
**Why it reads as generated:** three feels complete, so the model fills to three whether or not three things exist.
**Fix:** keep the items that carry facts; cut the rest. A real sequence of three steps is not a tell.

> Before: The report is clear, concise and actionable, giving you the insights, context and confidence you need.
> Facts available: the weekly report ranks pages by clicks lost.
> After: The weekly report ranks your pages by clicks lost, so you know which one to fix first.

> Keep: Connect the CRM, map the fields, run the first sync. (Three real steps, in order.)

### B2. Repeated openings and synonym cycling (strong when three or more in a row)

**Signs:** "This means… This allows… This ensures…"; every paragraph starting "By…" or "With…"; the same product called "the tool", "the platform", "the solution" and "the software" in four sentences.
**Fix:** one name for one thing. Merge sentences that start the same way, or start with the actor or the action.

> Before: The tool syncs your CRM. The platform then scores each lead. The solution finally routes them to the right rep.
> After: The tool syncs your CRM, scores each lead and routes it to the right rep.

### B3. Dashes as the default joint (weak alone; strong when frequent)

**Signs:** em dashes or spaced hyphens joining clauses in most paragraphs; dash pairs around asides; a dash before every punchline. More than about two per 500 words, with no author sample that uses them, is a tell.
**Fix:** choose the real relationship: a period, a comma, a colon, parentheses, or "because", "so", "but". Match the author's rate if their sample uses dashes.

> Before: Onboarding — which used to take weeks — now takes days — and customers notice.
> After: Onboarding used to take weeks. Now it takes days, and customers notice.

### B4. Stacked qualifiers (weak alone)

**Signs:** "can potentially help", "may possibly", "in many cases it might", "typically tends to", "arguably one of the".
**Fix:** one qualifier at most, and only where the claim is really uncertain. Then ask what the uncertainty is about; the answer is usually the better sentence.

> Before: This approach can potentially help some teams to possibly improve their results in certain cases.
> After: This approach can help some teams improve their results. [NEEDS INPUT: which teams, and what result]

### B5. Uniform rhythm (strong across a piece)

**Signs:** every sentence 15–20 words; every paragraph three sentences; every section opening with a definition and closing with a summary line; on LinkedIn, a staircase of one-line paragraphs.
**Fix:** vary on purpose. Let a long sentence carry a chain of reasoning and a short one land a fact. Join staircase lines into paragraphs where the ideas connect.

> Before: Search behaviour is changing quickly. Buyers now ask assistants for recommendations. Brands need to appear in those answers. Visibility requires a new approach.
> After: Buyers now ask assistants which tools to shortlist, and the answer names three or four brands. If yours isn't one of them, the buyer never reaches your site to compare.

### B6. Hyphenated pairs everywhere (weak alone)

**Signs:** "data-driven, results-oriented, best-in-class, end-to-end, user-friendly, cutting-edge" in one paragraph.
**Fix:** most can go; the rest become plain words. Keep the hyphen only before a noun where it's grammatical ("a two-step setup"), not after it ("the setup is two steps").

### B7. Passive voice and missing actors (weak alone)

**Signs:** "Insights are surfaced automatically." "Mistakes were made." "No setup needed." "Decisions can be made faster."
**Fix:** name who does what.

> Before: Insights are surfaced automatically and decisions can be made faster.
> After: The dashboard shows the insights automatically, so your team can decide faster.

---

## C. Inflation and borrowed authority

### C1. Inflated significance (strong)

**Signs:** "plays a pivotal role", "marks a turning point", "stands as a testament to", "has never been more important", "in an ever-evolving landscape", "a fundamental shift", "reshaping the industry".
**Fix:** state the ordinary fact.

> Before: Content operations play a pivotal role in the ever-evolving landscape of B2B marketing, marking a fundamental shift in how teams create value.
> After: Content operations decide how fast a B2B team can publish and update pages.

### C2. "-ing" tails that add fake depth (strong)

**Signs:** a fact followed by ", ensuring…", ", highlighting…", ", empowering teams to…", ", fostering collaboration", ", reflecting the company's commitment to…".
**Fix:** cut the tail, or turn it into a real consequence with "so".

> Before: The new dashboard shows spend by channel, empowering teams to make data-driven decisions and fostering alignment across departments.
> After: The new dashboard shows spend by channel, so finance and marketing work from the same numbers.

### C3. Puffery (strong in product copy)

**Signs:** powerful, intuitive, best-in-class, world-class, revolutionary, innovative, next-generation, effortless, cutting-edge, state-of-the-art.
**Fix:** swap the adjective for the differentiator or proof point. Keep the pitch.

> Before: Acme is a powerful, intuitive, best-in-class platform that revolutionises the way finance teams handle invoices.
> Facts available (example): Acme matches invoice PDFs to purchase orders; in its customer study, median approval time fell from 6 days to 2.
> After: Acme matches each invoice to its purchase order. In its customer study, median approval time fell from six days to two.

### C4. Unnamed authorities (strong)

**Signs:** "Studies show…", "Experts agree…", "Research suggests…", "Industry reports indicate…", "Many companies…", "Leading brands…".
**Fix:** name the source and link it, or cut the claim, or flag it. Never invent a source to fill the gap.

> Before: Studies show that personalised emails perform significantly better.
> After (source known): In <source, year>, personalised subject lines lifted open rates by <n> points.
> After (no source): Personalised emails can perform better. [VERIFY: source for the lift]

### C5. Avoiding "is" and "has" (strong when repeated)

**Signs:** "serves as", "stands as", "acts as", "functions as", "boasts", "features", "offers" used where "is" or "has" fits.
**Fix:** use the plain verb.

> Before: The integration serves as a bridge between HubSpot and your warehouse and boasts over 40 prebuilt connectors.
> After: The integration connects HubSpot to your warehouse and has more than 40 prebuilt connectors.

### C6. Stock vocabulary (judge by density)

One of these in a page is normal. Three in a paragraph, or the same one across every section, is a tell. Replace with the plain word or cut.

| Stock word or phrase | Plainer choice |
|---|---|
| delve into, dive into, explore | look at, cover, or cut |
| leverage, utilise, harness | use |
| robust | reliable, or say what it withstands |
| seamless, seamlessly | say what doesn't break, or cut |
| streamline | speed up, simplify, or say which step goes away |
| empower, enable | let, help |
| unlock, unleash | get, open, start |
| elevate, supercharge, take to the next level | improve, or say by how much |
| foster, cultivate | build, encourage |
| crucial, pivotal, vital, key (everywhere) | important, or cut and let the fact show it |
| comprehensive, holistic, end-to-end | complete, or list what it covers |
| landscape, realm, ecosystem, space (abstract) | market, field, or name it |
| navigate (figurative), journey, embark | handle, process, start |
| tapestry, symphony, fabric, weave | cut |
| testament, underscore, highlight (verb), showcase | show |
| intricate, nuanced, meticulous | name the detail |
| transformative, revolutionise, reimagine, reshape | change, or say what changed |
| ever-evolving, fast-paced, rapidly changing | cut, or name the change |
| game-changer, game-changing, cutting-edge, state-of-the-art | cut, or give the proof |
| synergy, paradigm, ecosystem play | cut |
| moreover, furthermore, additionally (as openers) | also, and, or nothing |
| it's worth noting that, it's important to note that | cut; state the point |
| in today's world, in an era where, in the realm of | cut |
| at the end of the day, when all is said and done | cut |

Watch for figurative "gate", "unpack", "lean into", "double down" and "quietly" (as in "quietly reshaping") too. Model vocabulary shifts between releases; the structural patterns above last longer than any word list.

### C7. False "from X to Y" ranges (strong)

**Signs:** "From startups to enterprises", "from strategy to execution", "everything from SEO to social" where the ends don't form a scale.
**Fix:** say who or what is actually covered.

> Before: From solo founders to global enterprises, from strategy to execution, Acme has you covered.
> Facts available (example): plans from 1 seat to over 5,000.
> After: Acme's plans start at one seat and go past 5,000.

### C8. Precise numbers with no source (strong; flag, don't fix)

**Signs:** "73.4% of marketers…", "according to a 2023 report", a decimal place on a survey result, a named report you can't find.
**Fix:** this is a fact problem, not a style one. Don't round it, reword it or keep it quietly. Add `[VERIFY: claim]` and send it to the fact check.

---

## D. Formatting by rule

### D1. Bold scattered through sentences (weak alone)
**Fix:** bold only what a scanning reader must find (a warning, a defined term on first use). Most paragraphs need none.

> Before: Our **AI-powered** platform helps **marketing teams** track **share of voice** across **every major engine**.
> After: The platform tracks your share of voice across ChatGPT, Perplexity, Gemini and Google's AI Overviews.

### D2. Lists where every item starts with a bold label (strong)
**Signs:** "- **Speed:** Pages load faster." "- **Security:** Data is encrypted." Label and sentence say the same thing.
**Fix:** a sentence or a plain list. Keep labels only in reference material a reader scans by label (a glossary, a spec table).

> Before:
> - **Speed:** Reports now load faster.
> - **Accuracy:** Numbers now match Search Console.
> - **Flexibility:** You can now filter by country.
> After: Reports load faster, match Search Console and can be filtered by country.

### D3. Title Case In Every Heading (weak alone)
**Fix:** sentence case, unless the brand's style uses title case.

### D4. Emoji as bullets or decoration (strong in documents)
**Fix:** remove from articles, reports, emails and docs. In social posts, keep only what the brand's voice uses, inline, never as list bullets.

### D5. Over-sectioning and list-ification (strong across a piece)
**Signs:** a heading every two or three sentences; an argument broken into bullets so the "because" between points disappears.
**Fix:** merge thin sections; turn bullets that depend on each other back into prose.

### D6. Mixed quotation marks (weak alone)
**Fix:** make them consistent with the target. Markdown, HTML and code-adjacent text take straight quotes; typeset documents can keep curly ones throughout.

---

## E. Leftovers from the chat and the draft

### E1. Chatbot residue (strong; one sighting is enough)
**Signs:** "Great question!", "Certainly!", "Absolutely!", "Here's a revised version:", "I hope this helps", "Let me know if you'd like me to expand", "Would you like a shorter version?", "As an AI…".
**Fix:** delete. The deliverable starts with its first real sentence.

### E2. Knowledge-limit disclaimers and guesses (strong)
**Signs:** "As of my last update…", "While specific details are limited, it's likely that…", "It is believed that…".
**Fix:** state what the source shows and nothing more, or cut. Never present a guess as a fact.

> Before: While details about the company's founding are limited, it was likely established in the early 2010s.
> After: The sources reviewed don't give a founding date. [NEEDS INPUT: founding year]

### E3. Writing about the document (strong)
**Signs:** "In this article, we will explore…", "This guide covers…", "As mentioned above…", "Now that we've covered X, let's turn to Y", "In conclusion", "To sum up", "This revised version…".
**Fix:** start with the subject. Cut navigation sentences; headings do that work. Mention earlier versions only in change logs.

> Before: In this article, we'll explore what pipeline coverage is and why it matters for your team.
> After: Pipeline coverage is open pipeline divided by the quarter's target. It tells you early whether the quarter is reachable.

### E4. A heading repeated as the first sentence (strong)
> Before: ## Why speed matters / Speed matters. When pages are slow, visitors leave.
> After: ## Why speed matters / When pages are slow, visitors leave.

### E5. An upbeat ending that says nothing (strong)
**Signs:** "The future looks bright.", "By implementing these strategies, you'll be well on your way to success.", "Happy optimising!", "The possibilities are endless."
**Fix:** end on the last useful fact, the next step, or the brand's CTA.

---

## F. Marketing tells

### F1. Universal openers (strong)
**Signs:** "In today's fast-paced digital world…", "In an era where…", "Picture this:", "Imagine a world where…", "Now more than ever…".
**Fix:** open with the reader's situation, the answer or the claim.

> Before: In today's fast-paced digital world, marketers face more pressure than ever to prove ROI.
> After: Your CFO wants to know which campaigns sourced last quarter's pipeline, and the CRM can't say.

(Only if that's the brief's reader and problem. Otherwise open with the claim the piece makes.)

### F2. "Whether you're an X or a Y" (strong)
**Signs:** "Whether you're a seasoned marketer or just starting out…", "whether you're a startup or an enterprise".
**Fix:** write for the one reader the piece is for.

### F3. Stock pitch phrases (strong)
**Signs:** "Look no further.", "Say goodbye to X and hello to Y.", "We've got you covered.", "Take your X to the next level.", "What are you waiting for?", "The wait is over."
**Fix:** cut, and let the offer and the CTA do the work.

### F4. Benefits any product could claim (strong)
**Signs:** "save time and money", "boost productivity", "drive growth", "focus on what matters most", "work smarter, not harder".
**Fix:** the logo-swap test. Replace with the benefit only this product delivers, with its proof, or flag the gap.

> Before: Save time and focus on what matters most.
> Facts available (example): the integration removes the weekly CSV import.
> After: Stop importing the weekly CSV; the integration pulls it for you.

### F5. Stacked pain questions (strong)
**Signs:** "Tired of X? Struggling with Y? Wish you could Z?"
**Fix:** one question at most, and only if it's the reader's real question. Usually a statement is better.

### F6. Hype punctuation and certainty (weak alone)
**Signs:** exclamation marks in a row, "guaranteed", "never miss a lead again", "always".
**Fix:** one exclamation mark at most, and only if the voice uses them. Absolute promises stay only if the product makes them in writing.

---

## G. Writing for the wrong reader

### G1. Re-explaining what the reader knows (strong in replies and expert content)
**Signs:** an email reply that restates the request before answering; a piece for SEO leads that defines "keyword"; three sentences of background before the decision.
**Fix:** start where the reader is. Lead with the answer or the decision; give background only where the reader lacks it.

> Before: Thanks for your question about the renewal. Renewals are an important part of our relationship, and we want to make sure the process is clear. To answer your question, yes, the discount applies.
> After: Yes, the discount applies to the renewal.

---

## When a flagged construction should stay

- The author's sample uses it at about that rate.
- A contrast corrects a belief the reader actually holds, with evidence.
- A list of three is a real sequence or a complete set.
- A hedge carries legal or factual meaning ("may", "subject to approval").
- A repeated word is deliberate for clarity (the same product name each time is correct).
- Bold marks a warning the reader must not miss.
- The text is a quotation, a title, or a product name that contains a watched word.

Unsourced claims, formal tone, a single transition word, curly quotes or one dash prove nothing on their own.
