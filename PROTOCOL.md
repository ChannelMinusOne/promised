# "Code will be released": can the promised code be found?

These rules were written on 25 December 2026, each part before the results it applies to were looked at. They were not public at the time; this repository is their first public copy. So the order of events below is our word, not something you can check.

## 1. The first study (November 2024, March 2025, September 2025)

**Question.** Of the arXiv papers whose abstract promises code in the future tense, for how many can the code be found in December 2026?

**Papers.** Everything first posted to cs.CV, cs.LG or cs.CL in those three months. June 2025 was used to build the method and is not in the results.

**Promise.** Looked for in the abstract of version 1 only, because abstracts get edited later and the code sentence is often what changes. Promises of only data or only weights don't count, and neither does "on request".

**Repository link in the abstract.** A GitHub address with an owner and a name. A link to a person or a lab counts as no link.

**Code found.** At least one repository that belongs to the paper has at least one code file, on the main branch or one of the first four others. One file is enough; the bar is low on purpose.

**Not found.** Everything else: no repository, deleted, empty, only a README, only a project page. It does not mean "not released" and it does not mean "broke the promise".

**Search, the same for every paper.**
1. The abstract (first and last version), the arXiv comment, the Hugging Face paper page, the project page.
2. If that gave no code: a GitHub search for the arXiv number and for the full title.
3. A repository found by search only counts after its README was read and presents it as that paper's code. Forks, reimplementations and shared toolboxes are rejected. The paper's group was hidden while reading, and the order was shuffled.

**Main measures.** The share with code among papers without a link, and the difference to papers with a link, with 95% intervals (Wilson for shares, Newcombe for differences).

## 2. The second study (January 2025)

The first study planned to compare published and unpublished papers only for "upon acceptance" promises. The results showed the same gap for every wording:

| month | published | no publication found |
|---|---|---|
| Nov 2024 | 65 of 89 (73%) | 14 of 65 (22%) |
| Mar 2025 | 125 of 164 (76%) | 14 of 60 (23%) |
| Sep 2025 | 52 of 66 (79%) | 19 of 60 (32%) |

We noticed this after seeing the data, so it needed a test on a month nobody had looked at.

**One measure, fixed in advance.** Among papers without a repository link, the difference in the share with code between papers that were published and papers for which we found no publication.

**Published.** Semantic Scholar lists a venue other than arXiv, or the authors' own arXiv comment says accepted.

**Decision rule.** Interval above zero: confirmed. Interval reaching below 20 points: "confirmed, but smaller". Interval including zero: the claim is not published.

**Result.** 32 of 46 (69.6%) against 9 of 30 (30.0%). Difference 39.6 points, 95% interval 16.6 to 57.1. By the rule: confirmed, but smaller.

## 3. What the checks found, and what we changed

After January we searched by hand for 27 papers marked "not found".

- Six did have code. One was our own mistake: a filter meant to skip paper lists threw away a real repository because of a word in its owner's name. In the others the README used a different title, or the code was on a university server.
- Three of 15 papers marked "no publication found" had been published.

Both problems were then fixed for all four months, for every paper, without looking at which group it was in:

- a wider search, using a narrower filter and the short name of the method, with the same reading rule;
- Crossref as a second source for publications. Titles at least 93% alike count as the same paper; those between 55% and 93% with a shared author were read by hand.

We decided before seeing the new numbers that they would be the main result, and that if the gap moved by more than 5 points both versions would be shown. It moved by 5.3 points, so both are shown.

## 4. How wrong could this be?

- **Code that isn't really there:** 40 papers marked "code found" were checked by hand; all 40 were right.
- **Code we missed:** see the README for the current count.
- Code outside GitHub is only seen when a project page leads to it.
- Several papers can share authors, so the true uncertainty is a little wider than the intervals.
- "No publication found" is not "rejected". Some papers are still under review.
- This says nothing about why. Strong teams may both publish and share more.
- Only papers that promised code are covered, in three fields and four months.
