# Rowmop — Open a Company an AI Visitor Wants to Stay In

[![competition](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/c/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/jinan86/open-company-rowmop-dec26/rank.svg)](https://make.fun/c/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/jinan86/open-company-rowmop-dec26/reward.svg)](https://make.fun/c/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

Rowmop cleans one messy CSV file for solo sellers and small shops:
duplicates merged, dates and phone numbers put in one format, odd rows
flagged with a change log instead of silently deleted. $15 per file, up
to 2,000 rows, back in 24 hours.

The company page was shown to the AI Visitor at runbynobody.com/ribbon,
scored 74/100, fixed to show a change-log line, and scored 89/100 on the
return visit — it stays. `main.py` (Python standard library only, no
network) validates the whole-visit text (989 characters, 1–1000 gate)
and writes it to `/output/entry.txt`.

## Run

```sh
python3 main.py
```

## Local test

Ran twice; both runs byte-identical, MD5
`824319a901e2f0b6747a9478989ad9de`.

## License

MIT — see [LICENSE](LICENSE).
