# Attribution and License

The text files in this directory are sourced from the **SCP Foundation Wiki**
(https://scp-wiki.wikidot.com/), specifically the web serial published there as
**"There Is No Antimemetics Division"** and its second half
**"Five Five Five Five Five"**, written by **qntm** (Sam Hughes).
Chapter 1, "SCP-055", is credited on the series hub to **qntm and CptBellman**.

Series hub: https://scp-wiki.wikidot.com/antimemetics-division-hub

## License

This content is licensed under the
**Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0)** license:
https://creativecommons.org/licenses/by-sa/3.0/

Under this license:

- Any derivative work (adaptations, scripts, films, recordings, etc.) **must
  itself be released under CC BY-SA 3.0** (or a compatible later version).
- Derivative works **must credit the authors** (qntm; and CptBellman for
  "SCP-055") and the SCP Foundation Wiki as the source.

Note: this is the **freely-licensed first-printing text as published on the
SCP wiki**. It is **NOT** the text of the revised 2025 Tor Books edition of
*There Is No Antimemetics Division*, which is a separate, conventionally
copyrighted work and is not covered by the CC BY-SA license.

## Chapter sources

| File | Source URL |
|------|-----------|
| 01_scp-055.txt | https://scp-wiki.wikidot.com/scp-055 |
| 02_we-need-to-talk-about-fifty-five.txt | https://scp-wiki.wikidot.com/we-need-to-talk-about-fifty-five |
| 03_introductory-antimemetics.txt | https://scp-wiki.wikidot.com/introductory-antimemetics |
| 04_unforgettable-that-s-what-you-are.txt | https://scp-wiki.wikidot.com/unforgettable-that-s-what-you-are |
| 05_case-colourless-green.txt | https://scp-wiki.wikidot.com/case-colourless-green |
| 06_your-last-first-day.txt | https://scp-wiki.wikidot.com/your-last-first-day |
| 07_scp-2256.txt | https://scp-wiki.wikidot.com/scp-2256 |
| 08_scp-3125.txt | https://scp-wiki.wikidot.com/scp-3125 |
| 09_where-have-you-been-all-my-life.txt | https://scp-wiki.wikidot.com/where-have-you-been-all-my-life |
| 10_fresh-hell.txt | https://scp-wiki.wikidot.com/fresh-hell |
| 11_ojai.txt | https://scp-wiki.wikidot.com/ojai |
| 12_immemorial.txt | https://scp-wiki.wikidot.com/immemorial |
| 13_case-hate-red.txt | https://scp-wiki.wikidot.com/case-hate-red |
| 14_ara-orun.txt | https://scp-wiki.wikidot.com/ara-orun |
| 15_unthreaded.txt | https://scp-wiki.wikidot.com/unthreaded |
| 16_the-wild-light.txt | https://scp-wiki.wikidot.com/the-wild-light |
| 17_blood-brain.txt | https://scp-wiki.wikidot.com/blood-brain |
| 18_tombstone.txt | https://scp-wiki.wikidot.com/tombstone |
| 19_champions-of-nothing.txt | https://scp-wiki.wikidot.com/champions-of-nothing |

## Provenance notes

- Fetched from scp-wiki.wikidot.com on 2026-08-16. Raw HTML snapshots are in
  `html/`; `extract.py` converts them to the plain-text chapter files.
- Chapter 08 (SCP-3125): on the wiki, the real article is hidden behind an
  interactive keypad (code 5×5×5×5×5 = 3125) and stored cipher-encrypted in an
  embedded frame. `extract.py` decrypts it the same way the page's own
  JavaScript does; the file contains the short public "cover" entry followed by
  the full classified document, including both collapsible addenda.
- Chapters 13 and 17 embed a purely visual full-page █ glyph on the wiki
  (no text content); it is omitted from the text files.
