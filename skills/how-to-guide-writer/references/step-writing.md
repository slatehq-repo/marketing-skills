# Step writing, screenshots and testing

Read this at steps 5–9. Examples use a fictional product, "Ledgerly", and fictional labels.

## Writing a step

### One action, verb first, place before action

| Weak | Better |
|---|---|
| Next, you'll want to go ahead and click on the integrations option. | In the left sidebar, select **Integrations**. |
| Open settings and paste your API key, then save. | 1. Open **Settings** > **API**. 2. Paste your key into **API key**. 3. Select **Save**. |
| Configure the sync as needed. | Under **Sync frequency**, choose **Every hour**. |
| Click the button. | Select **Add integration** (top right). |

### Say what the reader should see

After each step, or after a short group of steps that change nothing visible, tell the reader how they know it worked:

> Select **Test connection**.
> You should see a green "Connected" badge next to the account name. If you see "Permission denied", go to Troubleshooting.

### Decision points

> If your workspace uses single sign-on, you'll be sent to your identity provider. Sign in there, then return to step 6.

Keep branches short. If a branch needs more than three steps, make it its own section or its own guide.

### Why, only where the reader would hesitate

> Select **Read and write** access. Read-only access lets the first sync run, but later steps fail when Ledgerly tries to tag records.

No "why" for routine actions. Each extra sentence is something a skimming reader has to get past.

## Formatting conventions

Pick one set and use it everywhere in the guide:

- Interface elements (buttons, tabs, menu items, field names): **bold**, exactly as written in the product, including capitalisation.
- Menu paths: **Settings** > **API** > **Keys**.
- Anything the reader types, commands and values: `code formatting`.
- Placeholders the reader replaces: `<your-workspace-id>`, explained the first time.
- Keyboard shortcuts: Ctrl+S (Windows) or Cmd+S (Mac).
- Numbers: a continuous numbered list; don't restart numbering inside a section unless it's a separate procedure.
- Select, not click, when the action works with keyboard or touch as well.

## Screenshots

### When to include one
- The reader must find a small or ambiguous element.
- The screen changes enough that the reader needs to recognise where they are.
- The result of a step is easier to confirm visually (a success badge, a populated table).

Skip screenshots for routine clicks between those moments. A guide with a screenshot per click is slower to read and harder to keep current.

### Capture spec
- **Crop** to the panel that matters, with enough context to locate it.
- **Mark** the element: one box or arrow, in a colour that stands out from the product's own palette.
- **Hide** names, emails, keys, tokens, account IDs and customer data. Use a test account with neutral data where possible.
- **Consistent state:** same theme (light or dark), same window size, same test data across the guide.
- **Caption:** what to notice, in one line: "The **Sync frequency** menu, set to **Every hour**."
- **Alt text:** what the image shows, for someone who can't see it: "Ledgerly integration settings with the Sync frequency menu open and Every hour selected."
- **File name:** `<guide-slug>-step-<n>.png`.

### Sources of screenshots
- Public pages (sign-up, pricing, public docs): a screenshot tool, full page or the first screen.
- Screens behind a login: the agent's browser session during the test run, or the user's captures.
- When neither is available: a placeholder `[SCREENSHOT: step <n> | what it shows | alt text]` with capture instructions in the screenshot list.

## Troubleshooting

Collect failures from, in order: what went wrong in your own test run, the product's help centre and status notes, support tickets the user can share, community forums and video comments. Write each as:

| Symptom | Likely cause | Fix |
|---|---|---|
| "Permission denied" when testing the connection | The connecting user isn't an admin in the source account | Ask an admin to connect, or grant the role, then repeat step 4 |
| First sync shows 0 records | The sync is still running; large accounts take longer | Wait 10 minutes and refresh; check **Sync history** for errors |

Only list causes you have evidence for. "Try clearing your cache" with no evidence is noise.

## The final check

Give the reader one concrete way to prove the task worked:
- Create a test record and watch it appear on the other side.
- Run a command that returns a known value.
- Find the success message or status in a named place.

## Testing the written guide

1. Start from the reader's starting point, not from where your test account ended up. A fresh test account or a colleague is best.
2. Follow only what the guide says. Don't use anything you remember from the first run.
3. Every time you need knowledge that isn't on the page, write it down: that's a missing step or prerequisite.
4. Time it. The "about <n> minutes" in the header comes from this run.
5. Record the date, version or plan, and who tested it.

## Evidence marks in the test log

| Mark | Meaning | Can ship? |
|---|---|---|
| Tested | Performed in this run; label and result confirmed | Yes |
| Docs | Taken from official documentation with its date; not performed | Yes, if the header says which steps weren't run |
| Unverified | From a video, forum or older guide | No, until tested or confirmed in docs |

## Keeping guides current

- Put "Last tested <date> on <version or plan>" at the top.
- Set a re-test trigger: the next product release that touches these screens, a UI redesign, or every three to six months for fast-moving products.
- When a label changes, update the text, the screenshot, the caption and the alt text together.
