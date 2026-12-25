# promised

"Code will be released." We went back to 911 AI papers that said this in their abstract and looked for the code in December 2026, one to two years later.

**Page with menus: https://channelminusone.github.io/promised/**

Main result, for the 580 papers that gave no repository link next to the promise:

| | code found | share (95% interval) |
|---|---|---|
| published | 293 of 406 | 72% (68 to 76) |
| no publication found | 49 of 174 | 28% (22 to 35) |

The gap is there in each of the four months, for each wording of the promise, and if you ask for three code files instead of one.

## How it was tested

We saw the gap in three months of papers, fixed the method, and tried it on a month we had not looked at (January 2025): 32 of 46 against 9 of 30. The rules are in [PROTOCOL.md](PROTOCOL.md), including the two mistakes our own checks found and what the numbers were before we fixed them (75% and 26%).

## What we know is still wrong

- We searched by hand for 62 papers marked "not found". Five had code, all of them published papers. Corrected for that, the shares would be about 75% and 28%.
- We then looked up all 174 papers with "no publication found" again, in OpenReview and Crossref. Nine had been accepted after all; seven of those have code. With them moved the shares are 72% and 25%. The table above keeps the version we had decided on beforehand. `papers.csv` has both labels.

## Files

- `papers.csv`: one line per paper, in random order, without titles, numbers or links. `code_files` is grouped (0, 1-2, 3+).
- `recompute.py`: every percentage from that file, with intervals. Plain Python, no packages.
- `index.html`: the page.

## Why no names

"No code found" does not prove anyone broke a promise. We miss some, and some papers are still under review. If you wrote one of these papers and want to know what we found, ask [@ChannelMinusOne](https://x.com/ChannelMinusOne) and we will look again.

## Related work

Enric Cervera, "Is the Source Code There, and Does It Run? Availability and Reproducibility in Robotics", [arXiv 2612.13548](https://arxiv.org/abs/2612.13548), looks at published robotics papers and also runs the code it finds.
