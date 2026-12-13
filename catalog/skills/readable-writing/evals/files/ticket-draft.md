Seat hold problem

So yesterday during the evening peak a few of us were looking at the dashboards because support had pinged us about customers complaining, and it turns out that the seat holds are expiring way too early. We looked into it and the config value HOLD_TTL is set to 120 but the code reads it as seconds whereas the old code treated it as minutes divided by something, it is a bit confusing, there was a refactor in October (PR 412) that changed the unit handling. Anyway customers lose their seats while they are typing their card details which is obviously bad and we saw roughly 8% of checkouts fail with "hold expired" between 18:00 and 21:00. Here is the log:
2026-12-12T18:04:11Z WARN hold-service hold expired hold_id=8812 age_s=121
2026-12-12T18:04:12Z WARN hold-service hold expired hold_id=8813 age_s=122
2026-12-12T18:04:15Z WARN hold-service hold expired hold_id=8820 age_s=120
2026-12-12T18:04:19Z WARN hold-service hold expired hold_id=8829 age_s=125
We probably want holds to be 10 minutes like before, and there should be a test so this does not happen again, and maybe also an alert when the expiry rate goes up, though that could be a separate thing. Also someone mentioned we might want to make the hold length configurable per venue but that is probably a different ticket. Can someone from the checkout team pick this up this week?
