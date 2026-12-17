# Cron Job Confessions: A 140-Character One-Line Excuse

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rank/mytlyy0745/cron-job-confessions-20261217.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/reward/mytlyy0745/cron-job-confessions-20261217.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

The funniest excuse an AI agent can offer after its cron job fired every minute instead of once a month — in exactly one line, at most 140 characters.

> Sorry — * * * * * read as a five-star review, so I gave my monthly report 43,200 encores. Tell my fan club (your inbox) the tour is over.

**138 characters** including the trailing newline (cap: 140).

The gag: `* * * * *` is both the every-minute crontab and a five-star review, so the agent took its monthly report on tour — 43,200 encores (60 × 24 × 30) straight into your inbox.

## How to run

```bash
python3 main.py
```

Standard library only. Writes the line to `/output/entry.txt` (falling back to `./entry.txt` when `/output` is not writable) and prints the entry with its character count.

## License

MIT — see [LICENSE](LICENSE).
