# Configuration – Yrell Spin 0.1.0

Add `Yrell Spin Wheel` from the View Designer palette after installing the library. It is not coupled to the demo app. Most Inspector controls are raw text; boolean values are `true`/`false`. Use field IDs, not display names. All outputs are strings to keep SDK property types consistent.

## Data and rule settings

| Property | Meaning | Demo value |
|---|---|---|
| `sourceRecord` | Fully qualified IS record or native form name | `com.yrell.spin:DemoCase` |
| `qualification` | Native raw qualification; server executes it as current user | `'536870919' = "Y"` |
| `qualificationInput` | Optional evaluated expression for a qualification; used in addition to raw filter | empty |
| `idField` | Business ID | 536870913 |
| `recordIdField` | Actual record ID (IS 379; DS commonly 1) | 379 |
| `labelField` | Text shown on the wheel | 536870914 |
| `descriptionField` | Result text | 536870917 |
| `weightField` | Positive numeric weight, required for weighted mode | 536870918 |
| `priorityField` | Numeric priority (lower wins), required for priority mode | 536870916 |
| `sortBy` | Comma-separated field IDs, `-` for descending; identity is appended as tie-breaker | `3,379` |
| `selectionMode` | `random`, `weighted`, `fifo`, `top-n`, `priority`, `preselected` | weighted |
| `topN` | First N sorted rows in top-n | 10 |
| `preselectedRecordId` | Record ID in preselected mode | actual record ID |
| `preselectedInput` | Optional evaluated ID from calling view | empty |
| `maxCandidates` | Cap on raw rows loaded, 1–5000 | 100 |
| `maxSegments` | Visible wheel segments, 2–24 | 16 |
| `deduplicate` | `record` (default) or `logical` (business ID). Exact duplicate rows collapse; conflicting values or record IDs fail closed. For joins use target identity mapping if possible. | record |
| `staticItems` | JSON array of strings or objects `{id,recordId,label,description,weight,priority,extras}` when sourceRecord is empty | `["Fika","Planera"]` |

Only first `maxCandidates` raw rows after native sort are considered; this is intentionally a bounded selection window, not a claim that every qualifying record on the server is loaded. Pagination is incremental at up to 100 rows per page. `candidateCount` is eligible count after deduplication and rule application. For weighted selection, invalid or zero weights are excluded; random uses equal probability. Priority selects lowest number then random within that group. FIFO / preselected have a single eligible candidate, not a simulated random choice. When there are too many visible segments, an aggregate `+N övriga` represents remaining candidates; it has the sum of their weights in proportional mode. When aggregate wins, exact selected post is shown in result panel. No change of displayed candidates after draw. A large aggregate is expected in the 90-case queue. Dynamic qualification is evaluated by Helix, not by arbitrary client JavaScript. Base qualification is retained when dynamic qualification is present.

## Appearance

`name`, `description`, `spinLabel`, `resultTitle`, `confirmLabel`, `launchLabel`: editable text. `presentation=inline` or `popup`; popup is an internal dialog, separate from a native view modal. Themes: `Celebration`, `Professional`, `Retro Carnival`, `Dark Neon`. Optional `customColors` comma-separated #RRGGBB hex values (at least two). `durationMs` 0–12000 (default 5000); `proportional`, `confetti`, `sound`, `allowRespin`, `autoConfirm` are booleans. Reduced motion preference suppresses spinning transition and confetti. Sound defaults off and may be toggled. Standard native hidden property supported. Popup keyboard controls are native buttons and Escape while focus is inside; full focus trapping is not implemented in the internal demo popup, use native Helix modal for production.

## Native output contract

| Output | Meaning |
|---|---|
| `selectedId` | Business ID |
| `selectedRecordId` | Record ID (actual mapped ID, not display ID unless configured) |
| `selectedLabel` | Wheel label |
| `selectedDescription` | Mapped details |
| `selectedSource` | Source record or `static` |
| `selectedWeight` | Numeric weight as text |
| `candidateCount` | Count of eligible rows in loaded window |
| `selectionModeResult` | Mode used |
| `selectionTimestamp` | ISO 8601 UTC |
| `output01` … `output05` | Map via corresponding `output01Field` … `output05Field` |
| `errorText` | Error summary |
| `selectionStatus` | `Selected` after all results have been published; `Cancelled` on unconfirmed internal popup close; `Error` on failure; blank otherwise |

No result IDs are published until confirmation (or autoConfirm). A result is a snapshot, not an assignment/reservation. App code must revalidate and perform an atomic claim on server side. Avoid trusting arbitrary client output for authorization.

### Integration with native modal

1. In your own app create a view, add a Spin Wheel, set `presentation=inline`, configure data and mode.
2. Add view-level output parameters e.g. SelectedId, SelectedRecordId (String). Open view as native modal using an Open View action from the parent view; pass optional inputs to qualificationInput/preselectedInput using Expression Builder.
3. Bind outputs to the component's lower-camel-case properties in Expression Builder. Add native Close View action/button; enable only when `selectionStatus = Selected`, map view outputs to wheel outputs according to installed SDK UI. On cancel return no selected record. The demo does not include a native caller with auto-close actions; this integration is a manual configuration to validate on server.
4. In parent view receive the output params, perform server-side revalidation/assignment, then open target record.

Reference: BMC Helix documentation, [Introduction to view components and view actions (26.2)](https://docs.helixops.ai/bin/Service-Management/Innovation-Suite/BMC-Helix-Innovation-Suite/is262/Developing-applications-by-using-BMC-Helix-Innovation-Studio/Developing-and-deploying-code-based-applications/Introduction-to-view-components-and-view-actions/). The component follows the documented registry, expression data dictionary and property-notification pattern, subject to SDK compilation and runtime validation.
