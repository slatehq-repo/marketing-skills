# Ad capture sheet and codebook

Use one row per ad in the capture sheet, then add a concept ID so variants roll up. Code concepts, not individual ads, with the lists below. Keep the lists fixed for the whole project so competitors are compared on the same terms.

## Capture columns

| Column | What to write |
|---|---|
| `competitor` | Brand name as the team uses it |
| `platform` | Meta or LinkedIn (Meta: note Facebook, Instagram, Messenger, Audience Network as shown) |
| `advertiser_page` | Exact page or company name in the library, with its URL |
| `library_link` | Link to the ad in the library, or its library ID |
| `country` | Country filter used for the search |
| `status` | Active or Inactive at capture |
| `start_date` | "Started running on" date (Meta) or first run date (LinkedIn) |
| `end_date` | Last run date where shown; blank if active |
| `days_running` | Capture date minus start date (or end minus start) |
| `versions` | Number of versions the library shows for this ad; 1 if none |
| `format` | From the format list below |
| `primary_text` | Body copy, first 300 characters |
| `headline` | Headline under the creative |
| `cta_button` | Button label (Learn more, Sign up, Download, Book now…) |
| `landing_url` | Final URL, without tracking parameters |
| `offer` | From the offer list below |
| `visual_notes` | One line: who or what is shown, text on the image, video length |
| `language` | Language of the ad |
| `eu_details` | Reach, impression range or targeting, only if the library shows them |
| `capture_date` | Date you captured the row |
| `concept_id` | Same ID for ads that share message and offer |

## Grouping rule

Two ads belong to the same concept when they make the same claim to the same kind of buyer with the same offer. Different images, video edits, headline wording or audiences are variants. A new claim, a new offer or a new persona makes a new concept.

## Angle (one primary per concept)

- **Problem**: names a pain or a cost of doing nothing.
- **Outcome**: promises a result (time saved, revenue, fewer errors).
- **Proof**: leads with customers, numbers, ratings or awards.
- **Comparison**: names an alternative, "switch from", "unlike spreadsheets", or a competitor.
- **Category education**: explains a new way of working or a trend.
- **Product demo**: shows the product or a feature doing the job.
- **Authority**: founder or expert point of view, research findings.
- **Offer-led**: the deal is the message (discount, free month, free audit).
- **Event**: webinar, conference, live session (count separately).

## Offer

Demo or sales call · free trial · free sign-up (freemium) · gated content (guide, report, template) · ungated content · webinar or event · free tool, audit or assessment · discount or promotion · newsletter · consultation · purchase (consumer products).

## Format

- **Meta:** single image · video up to 15 seconds · video over 15 seconds · carousel · collection or instant experience · lead form ad.
- **LinkedIn:** single image · video · carousel · document · text ad · message or conversation ad · event ad · lead gen form (note it when the call to action opens a form inside LinkedIn).

## Funnel stage (an inference; label it)

- **Cold**: problem or category angle, explains what the product is, broad offer such as content or a free tool.
- **Consideration**: comparison, proof or demo angle, trial or demo offer.
- **Bottom or retargeting**: assumes the reader knows the brand ("still deciding?", "your trial", pricing or discount), or sends to pricing or sign-up.

## Proof type

Customer logos · named customer story · numbers (customers, results) · ratings or review badges · awards or analyst mentions · none.

## Longevity labels

| Label | Rule |
|---|---|
| Durable | Active and running 30 days or more at capture |
| New test | Started within 14 days of capture |
| Active testing | Concept has 3 or more variants or library "versions" |
| Stopped | Seen in an earlier capture, absent or inactive now |

A concept can carry two labels (durable and active testing). None of them is a performance result.

## Worked example (illustrative)

Two captures, four weeks apart, for one competitor on Meta in one country:

| Concept | Angle | Offer | Format | Capture 1 | Capture 2 | Reading |
|---|---|---|---|---|---|---|
| C1 "Stop copying data between tools" | Problem | Free trial | Video over 15 s | 3 variants, 41 days | 5 variants, 69 days | Durable and still being tested: their core bet |
| C2 "Rated <rating> by <n> teams" | Proof | Demo | Single image | 1 variant, 12 days | gone | Stopped after a short test |
| C3 "Switch from <your brand>" | Comparison | Discount | Carousel | absent | 2 variants, 6 days | New test aimed at you: flag it |

Values in angle brackets are placeholders, not data.
