# Balance audit prompt

```text
/balance /audit

Validate the attached encounter and simulation report against the repository
schemas and math model. Target player win rate is 50-60%, target median fight
length is 210-250 seconds, and fewer than 5% of wipes should be attributable
to unavoidable pattern overlap.

Separate model defects, content defects, and missing evidence. Recommend the
smallest high-leverage test changes, one variable per variant. Include the
same-seed retest plan, additional-seed confirmation, telemetry events, and
human playtest questions. Do not claim fairness from aggregate win rate.
```
