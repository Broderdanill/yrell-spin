# Test plan – 0.1.0

First-deploy native imports include 172 demo records; no manual seed loading required if Helix imports `.data` + `.options` successfully. Test first as admin in a fresh sandbox. Data is deterministic and synthetic, no customer data. Verify counts in Innovation Studio record management after deployment.

| Scenario | Source | Total records | Eligible expected | Rule |
|---|---|---:|---:|---|
| Ärendekö | DemoCase | 100 | 90 | weighted (5/2/1), excludes 10 disabled |
| Först i kön | DemoCase | 100 | 1 | AR-1001 |
| Topp tio | DemoCase | 100 | 10 | AR-1001 through AR-1010 |
| Välj person | DemoPerson | 20 | 20 | uniform random |
| Arbetsuppgifter | DemoTask | 40 | 12 | priority=1, excludes disabled |
| Lyckohjul | DemoPrize | 12 | 12 | uniform random |
| Förutbestämt | DemoCase | 100 | 1 | AR-1007 |
| Statisk lista | no record | 6 | 6 | uniform random, synthetic IDs |

- Open each scenario, verify candidate count, pointer stops at the selected segment, no double start, confirm shows ID and record ID. In aggregate case selected record can be one of the hidden candidates; compare its exact label in result panel.
- Check output mapping by adding a native Text/Rich Text component in a copy of the demo view and binding to `selectedId`, `selectedRecordId`, `output01`, `selectionStatus`. Test the parent modal integration as described in CONFIGURATION.md.
- Try closing popup before confirmation: no IDs should be published. After confirmation they remain until next launch/reload. Check double-click confirmation and stale async result after close.
- Try no matches, incorrect field ID, bad qualification, missing source and invalid weight. Error or empty state should be clear, not a fake selection.
- Test two users and restricted record permissions. No user should see records the authenticated SDK service denies; demo data and permissions need to be reviewed before production. Component never modifies records.
- Verify both SDK generated manifests contain `com-yrell-spin-wheel`; build script blocks absent manifest.
- Try sound toggle, reduced motion, mobile width and larger queue. Test native modal focus/return behavior on both SDK targets. Internal popup is a demo convenience, not a fully accessibility-certified modal.

`shared/tests` contains offline checks, not SDK integration tests. If the first build fails, retain Maven error and generated manifest for investigation. The SDK and server are not bundled.
