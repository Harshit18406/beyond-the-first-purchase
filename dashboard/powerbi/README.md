# Olist repeat purchase report

Open [the four-page preview](Olist_preview.pdf) for a quick review. It is a static rendering of the same layout and aggregate data, produced separately from Power BI Desktop.

## Open the editable project

1. Download the repository ZIP and extract it. Keep the two Olist folders beside `Olist.pbip`.
2. Open `Olist.pbip` in a current Windows version of Power BI Desktop that supports [Power BI projects](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview) and [PBIR](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report). Enable the project and enhanced report format options if required by your version.
3. Choose **Home > Refresh** to load the embedded snapshot. The model has no database credentials or local file paths. The first page should show 70,770 buyers and a 1.139% 90-day repeat rate.
4. Use **Save As** to create a PBIX copy if needed.

## Reading the pages

| Page | Scope |
|---|---|
| Repeat purchasing | Select a first delivery quarter to compare the same eligible buyers at 30, 60 and 90 days. The clock starts at completion of the first delivery. |
| Delivery performance | Filter by delivery quarter and route. Compare the promise gap in percentage points with the pattern by actual wait. Small segments may have no late orders. |
| Customer behaviour | Three separate populations cover first categories, first repeat baskets and reviews. Each panel has its own denominator. |
| Sales and pilot economics | Sales include all successful orders through the cutoff. The scenario table uses the fixed 90-day cohort. Test size is the combined number of assignments across both arms. |

The notes on each page describe the full sample and stay fixed during filtering. Each disconnected table represents a separate population. Customer counts and event counts are summed before computing rates. A repeat order is a later successful purchase. An item sent back for refund is outside the scope of this analysis.

## Refresh the underlying snapshot

The semantic model embeds compressed summaries from the repository analysis. Refresh in Desktop loads those summaries. To rebuild them from the original data, close Power BI Desktop, run the analysis from the repository root and then run:

```bash
python dashboard/powerbi/refresh_snapshot.py
```

Reopen the project and refresh. The script checks the reference totals before replacing the model partitions. New data or revised cohort definitions require updating those checks, page annotations and the PDF. The separate HTML dashboard and standalone measures.dax file are optional and are not dependencies.

The report definitions passed Microsoft schema validation. Field references and summary totals were checked against the Python outputs. Power BI Desktop rendering, refresh and DAX execution have not been tested.
