# Writing for the answer and the citation

The **extracted** and **cited** gates, plus the snippet that wins the click.
Search engines and AI engines read **passages**, not pages: a passage is lifted
alone, without the paragraphs around it. Every rule here follows from that.
Adapted from the Primo Academy trail (CC BY-SA 4.0, see
[the license note](LICENSE-primo-academy.md)) and from how Thayto's pages are
written.

## Title and description

- The title is the strongest on-page signal and the only text, with the
  snippet, that people see before deciding. About 50-60 characters (the cut is
  by pixel width); the query's words first, the brand last.
- Patterns: `Query - concrete benefit | Brand` for pages competing on a topic;
  `Question? Direct answer` for pages meant to be extracted;
  `Page | Brand` for navigation pages. Thayto's: "Analisar Currículo de
  Motorista de Caminhão Grátis — Nota de 0 a 100 | AjustaCV", "Headline
  LinkedIn para Enfermeiro: 4 Exemplos | AjustaLinkedIn", "Zety vale a pena no
  Brasil ou é melhor ajustar o currículo?".
- The description describes the page precisely, with its concrete specifics
  (110-160 characters); Google often rewrites it from the page, and a precise
  description survives either way. "Analise seu currículo de motorista de
  caminhão de graça: nota de 0 a 100, as palavras-chave que as vagas pedem (CNH
  E, CNH C) e os erros que mais tiram ponto nesta área. Sem cadastro."
- Title, H1 and first paragraph make the same promise. A title that promises
  "compare plans" over a signup form wins the click and loses the visit.
- Test titles one page at a time: change only the title of a page that already
  gets impressions, wait 2-3 weeks, compare CTR (not position).
- Open Graph and Twitter tags control link previews, not rankings; set them
  anyway (og:title, og:description, og:image 1200x630 with alt).

## Structure

- One H1 (the page's subject), H2 for sections, H3 for subsections, no skipped
  levels. Semantic elements: `header`, `nav`, `main` (one), `article`,
  `section`, `aside`, `footer`.
- H2s are the questions or claims a reader scans for, written as full
  statements: "Onde o Zety fica devendo para quem aplica pela Gupy", not
  "Desvantagens".
- Give headings an `id` so sections can be linked and extracted.
- Use the format the question calls for: a paragraph for "what is", an ordered
  list for "how to", a table for "X or Y".

## The answer-first block

Every page opens, right after the H1, with a paragraph that answers the page's
query by itself: 40-60 words, the fact or number first, no "this", "as we saw"
or "see below". Detail, caveats and examples follow. Thayto's matrix pages all
do this:

> Para analisar um currículo de motorista de caminhão, envie o arquivo ou cole o
> texto no analisador gratuito do AjustaCV: em segundos ele devolve uma nota de
> 0 a 100 em cinco categorias, com o que corrigir em cada uma. Nas vagas desta
> área, a nota cai sobretudo quando faltam termos como CNH E, CNH C e MOPP.

The same rule applies to every H2 section meant to answer a question: the
heading mirrors the question, the first paragraph under it answers it alone.

Checklist before publishing:

1. The heading is a question, or the phrase people actually type.
2. The first paragraph answers in 40-60 words.
3. Read alone, the paragraph makes sense.
4. It carries a concrete fact: number, deadline, name, example.
5. Detail and caveats come after, and nothing was cut from the page to make
   room. Shorten the answer, never the content.

## Self-contained passages

Read each section cut out of the page. Replace every pronoun that points to an
earlier paragraph with its noun ("Each team reviews the board weekly", not
"They should also review it weekly"). The quickest citability edit on any page
is this pronoun pass.

## The citable block

A citation needs something to attribute. A citable passage carries a claim, a
number, its source, a date, and an author on the page:

> Segundo a página de planos do Zety em setembro de 2026, o acesso de 14 dias
> custa R$ 8,70 e renova automaticamente por R$ 49,70 a cada 4 semanas.

The GEO paper (Aggarwal et al., KDD 2024, arXiv 2311.09735) measured content
tactics raising visibility in generative answers by up to 40%; adding statistics
and citing sources had the largest effects, along with fluent writing. It is one
study with one setup: take the direction, not the number.

Ways to put attributable material on a page:

- **Statistics with their source and year.** Your own data beats anyone's:
  aggregated usage numbers, scores, before/after measurements.
- **First-hand verification with a date.** "We checked the pricing page and the
  Reclame Aqui profile in September 2026."
- **A named, quotable rule.** Give your heuristic a name and one sentence
  ("Regra do Copiar e Colar Reverso"), so an engine can repeat it with your name.
- **Use the reader's terms, and their synonyms.** The words in the question and
  the variants people type (AjustaLinkedIn spells out "headline (título do
  LinkedIn)").
- **Visible author and dates.** Published and reviewed dates on the page, the
  author with a link to a real profile.

What does not help: word count for its own sake, keyword repetition, generic
claims ("the best solution"), and text written "for the AI" instead of for a
reader.

## E-E-A-T and YMYL

Four trust axes: **Experience** (lived it), **Expertise** (knows it),
**Authoritativeness** (others cite them), **Trust** (the page is honest and
checkable).

- Experience is the hardest to fake and the most forgotten: the detail only
  someone who used the product or did the job knows. It is what generated
  content lacks, and what separates your page from the one the AI already has.
- Show it on the page: who wrote or reviewed it and their link to the subject
  (one verifiable fact, not a bio), where each number came from, when the page
  was published and reviewed, and corrections when made. A short "about this
  page" block at the end covers three of the four axes.
- Site-wide: an about page that says who runs it, the company identity in
  `Organization` (AjustaCV names its legal entity), consistent profiles, an
  editorial policy (Minha Tiragem publishes `/sobre`, `/politica-editorial` and
  `/tarot-responsavel`).
- **YMYL** topics (money, health, safety, legal) demand review by someone
  competent and a source for every number. If the product touches money or
  personal data, even indirectly, apply that bar. When unsure, narrow the claim
  or cite the authority instead of sounding like one.
- Using AI to draft is not the problem; publishing without experience is.

## FAQ sections

Real questions (from Search Console, support, "People also ask"), each as an H3
with a one-paragraph answer under it, visible on the page. Mark them up as
`FAQPage` with the same text. Google stopped showing FAQ rich results in May
2026, but the markup still feeds other consumers, and FAQ blocks cover the
variants of a question that AI engines look for. Thayto's pages carry 3 to 7
questions each.

## Content decay

Every page loses position over time. Diagnose from Search Console before acting:

- Position and clicks down together: relevance lost (a better page exists or the
  format changed).
- Impressions up, CTR down: a snippet problem, not decay.
- Everything stable but traffic down: seasonality; compare with last year.

Then choose the cheapest fix that works:

| Action      | When                                          | Cost                          |
| ----------- | --------------------------------------------- | ----------------------------- |
| Update      | The page still answers, but facts aged        | Low: keeps its history        |
| Consolidate | Two pages answer the same question            | Medium: `301` the weaker one  |
| Rewrite     | The format no longer answers the question     | High: signals restart         |

Update facts and change `dateModified` together; changing the date alone is
manipulation and teaches engines to ignore your dates. When a URL embeds a stale
detail (`/plans-2023`), move it with a `301` and fix internal links. Review the
pages that lost the most every quarter.

## Rewrite pass for an existing page

1. Title and description match the query and the page's promise.
2. One H1, clean heading tree, headings as questions or claims.
3. Answer-first paragraph under the H1 and under every answering H2.
4. Pronoun pass on every section.
5. At least one citable block with number, source and date.
6. Author, published and reviewed dates visible.
7. FAQ with real questions, visible and marked up.
8. Links to the hub, sibling pages and the offer, with descriptive anchors.
