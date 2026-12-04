# Snippet block templates

Use the format the results page already shows for the query. Write the heading in the searcher's words, put the answer immediately below it, and keep the detail after the block. All examples below are fictional and only show the shape.

## Paragraph snippet

For "what is", "why", "does", "can", "how much" (when the answer is a range or rule) and definitions.

```html
<h2>What is <term>?</h2>
<p><Term> is <category> that <what it does or means>. <The one detail that
makes it distinct or the condition that matters>. <A short qualifier or
example if the length allows.></p>
<p><Detail: how it works, when it applies, exceptions, your angle.></p>
```

Rules:
- 40–60 words in the answer paragraph. Count them.
- Open by naming the subject ("Revenue churn is…"), not with "It is…" or "In this article…".
- The paragraph must make sense lifted out of the page: no "as we said above", no pronouns pointing to earlier sections.
- Plain, definitional wording; opinions and selling go in the next paragraph.
- One idea. If the honest answer is "it depends", give the deciding factor in the first sentence: "<X> costs between <a> and <b> a month, depending on <factor>."

Fictional example, query "what is a churn cohort":

> **What is a churn cohort?**
> A churn cohort is a group of customers who started in the same period, tracked together to see how many cancel over time. Comparing cohorts shows whether retention is improving, because each group is measured from its own start date rather than mixed with older customers whose churn behaves differently.

## Numbered list snippet

For "how to", "steps to", processes and ranked lists.

```html
<h2>How to <task></h2>
<p><One sentence: what the steps achieve and roughly how long they take.></p>
<ol>
  <li><Verb> <short instruction></li>
  <li><Verb> <short instruction></li>
  <li><Verb> <short instruction></li>
  <li><Verb> <short instruction></li>
</ol>
<h3>1. <Verb> <instruction></h3>
<p><Detail for step 1.></p>
```

Rules:
- A real `<ol>`. Google can also assemble a list from consecutive H2 or H3 step headings, but a compact list right after the heading is the most reliable.
- 4–8 items, each under about 10 words, each starting with a verb for steps.
- Keep every real step; don't cut a 12-step process to 8. Google shows the first several items and a "more items" link that sends clicks to you.
- Detailed sections for each step come after the list.

## Bulleted list snippet

For "types of", "examples of", "best <things>", "benefits of", "signs of".

```html
<h2><Number> types of <thing></h2>
<ul>
  <li><strong><Item name></strong>: <one-line description></li>
  <li><strong><Item name></strong>: <one-line description></li>
</ul>
```

Rules: items parallel in form (all nouns or all short phrases); the count in the heading matches the list; for "best" lists, the order reflects a stated criterion.

## Table snippet

For comparisons, prices, specs, rates, schedules, "X vs Y".

```html
<h2><A> vs <B>: <what is being compared></h2>
<table>
  <caption><What the table compares, and the date if prices or specs change></caption>
  <thead>
    <tr><th scope="col"><Attribute></th><th scope="col"><A></th><th scope="col"><B></th></tr>
  </thead>
  <tbody>
    <tr><th scope="row"><Price from></th><td><value></td><td><value></td></tr>
    <tr><th scope="row"><Best for></th><td><value></td><td><value></td></tr>
  </tbody>
</table>
```

Rules:
- A real `<table>` with a header row; no images of tables, no CSS grids pretending to be tables.
- 2–5 columns, up to about 10 rows; the attributes searchers decide on, with real values.
- Prices and specs carry a date or "as of" note, and match the rest of the page.

## Checks for every block

- The heading matches the question's wording closely enough that a searcher would recognise it.
- The block sits in the first third of the page, visible without clicks.
- It's in the HTML the server sends, not injected later by script.
- No `nosnippet`, low `max-snippet` or `data-nosnippet` on the page or section.
- The page around it still serves the whole query; a perfect block on a weak page rarely wins.

## Lost a snippet you held?

1. Search the query from the target country: is there still a snippet, has an AI Overview replaced it, or did another page take it?
2. If another page took it, compare the two answers on format, length, freshness and wording against the question.
3. Check whether your section changed in a recent edit (heading reworded, answer moved down, list turned into paragraphs).
4. Restore or improve the block; recheck after recrawl.
