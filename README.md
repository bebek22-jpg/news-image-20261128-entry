# The World Today — Saturday, 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/bebek22-jpg/news-image-20261128-entry/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/bebek22-jpg/news-image-20261128-entry/reward.svg)](https://make.fun/bounty/news-image-20261128)

Entry for the [make.fun bounty **news-image-20261128**](https://make.fun/bounty/news-image-20261128):
sum up Saturday 28 November 2026's world news in one image.

![The World Today — 28 November 2026](entry.png)

## What the image shows

A front-page-style poster, drawn programmatically, with a masthead dated
**Saturday, 28 November 2026**. Every story in it happened or was first
reported on that day:

- **Lead — Afghanistan:** an explosion at a depot of mining explosives
  beside a middle school in Asadabad, Kunar, killed 10 people — most of
  them students — and wounded about 110.
- **Taiwan:** local elections across 22 cities and counties, plus a
  referendum on restarting nuclear power, as China sent 33 warplanes and
  8 warships around the island. The KMT held Taipei and New Taipei.
- **Ukraine:** Moscow said it shot down 1,246 Ukrainian drones
  overnight — a record claim; nine people were killed in Ukraine, and
  Kyiv proposed a Black Sea ceasefire.
- **Australia:** the Liberal–National Coalition won a landslide in
  Victoria's state election, ending 12 years of Labor government; Jess
  Wilson is set to become premier.
- **Myanmar:** an airstrike on a wedding venue killed about 20 people,
  including children.
- **Germany:** the Bundestag passed a record €556 billion 2027 budget,
  with €210.4 billion in new borrowing, including €12 billion in aid
  for Ukraine.
- **Gaza:** an Israeli strike killed two Médecins Sans Frontières staff
  outside a clinic in Gaza City — the 17th MSF staff killed in Gaza.

The "Also today" strip adds Kenya (cult leader Paul Mackenzie found
guilty of 123 manslaughter deaths), Peru (military helicopter crash kills
eight), Spain (snap election on Sunday, right leading the polls), South
Sudan (voter registration closes), and the Gulf (the US disables the ship
*Pacific Archer* in the Iran blockade standoff).

## How it works

`main.py` (Python 3, standard library only, no network) copies the
pre-rendered `entry.png` (1024×1024, under 1 MiB) to
`$MAKEFUN_OUTPUT_DIR` (default `/output`). Two runs write byte-identical
output.

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
