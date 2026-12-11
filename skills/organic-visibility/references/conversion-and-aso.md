# Conversion and app stores

The **converted** gate. Organic traffic that does not become customers does not
pay for itself. Adapted from the Primo Academy trail (CC BY-SA 4.0, see
[the license note](LICENSE-primo-academy.md)), with Thayto's landing pages and
Thallis Ribeiro's offer rules. For deeper conversion design (pricing, checkout,
onboarding), the `revenue-centric-design` skill covers it.

## Promise alignment

The biggest organic leak is between the click and the first screen: the title
promised one thing and the page opens with another. The promise has three parts
that must tell the same story:

1. the title in the results page;
2. the first paragraph, which repeats the query and answers it;
3. the offer: what the person can do now, and what it costs.

Thallis Ribeiro states the same rule for ads: the page's first sentence is the
exact promise that brought the person in; when the page changes tone, money
leaks between the click and the landing.

## Landing structure

Order that Thayto's product pages follow:

1. Outcome headline and the first action in the first screen ("Antes de se
   candidatar, veja a nota do seu currículo"), with a free first step when
   possible (a free analysis, three without signup).
2. Proof shown, not claimed: before/after (the profile as the recruiter reads
   it, before and after), real scores, real examples.
3. How it works in three steps.
4. Price per tier, stated plainly, one-time when it is one-time.
5. Risk reversal written as specifics: deadline or refund, withdrawal period,
   "the order does not disappear", "you review before sending", "no empty
   promise".
6. FAQ with the objections people actually raise.
7. A last call to action that restates the outcome ("Uma vaga, um currículo.").

Thallis's rules for the offer behind the page:

- Sell the result, not "a tool with AI": the found bid, the alert that matters,
  the resume ready for that job.
- Write the offer in the buyer's words, about the pain solved in a few clicks,
  not in the system's vocabulary.
- A plain page that states the offer well beats a polished one that does not;
  test the offer before polishing the page.

## Forms and trust

- Ask only what the first value needs (often just email); collect the rest
  after the person uses the product.
- Error messages explain why ("we need your email to send the access link").
- No dark patterns: hidden renewals, pre-checked boxes, hard-to-find
  cancellation. They inflate one week and cost reviews, refunds and the
  "is it worth it" page someone will write about you.
- The 404 page and empty internal search results offer the closest page and a
  search; log the empty searches as missing pages.

## Measuring conversion

- Conversion per organic session, per landing page, not the site average.
- Watch activation too: a page with high signup but low activation attracts the
  wrong people.
- A high conversion rate with short sessions often signals a promise mismatch on
  other pages.

## App store optimization (ASO)

When the product has an app, the store is a second search engine.

- iOS indexes the name (30 characters), subtitle (30) and the keyword field
  (100, comma-separated without spaces, real synonyms, no repeats of words
  already in name or subtitle). Google Play indexes the title and the
  description, written naturally.
- The first screenshot is the sales argument; later ones are details. Never
  open with the login screen.
- Store ranking weighs retention, uninstalls, rating and volume of reviews, and
  install size, not only downloads.
- Use App Store Connect and Play Console as the store's Search Console:
  impressions, page views to installs, search terms. Test icons and screenshots
  with product page optimization.
- The store listing, the marketing URL on the site and the first run of the app
  tell the same story; a mismatch shows up as uninstalls.
- On the site, describe the app with `MobileApplication` JSON-LD and link both
  stores, and tell agents in `llms.txt` when to recommend it, as Minha Tiragem
  does.
