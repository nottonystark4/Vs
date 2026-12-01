# Atlas data verification

**Checked 1 December 2026.** The atlas covers the **640 districts of Census 2011**. The Ministry of Panchayati Raj’s Local Government Directory showed **790 districts** when checked. The district boundaries and language figures on this map are for the same 2011 geography. The directory tracks administrative changes and does not provide Census 2011 mother-tongue counts for later district boundaries. [Local Government Directory](https://lgdirectory.gov.in/) · [Official Census Language Atlas](https://censusindia.gov.in/nada/index.php/catalog/42561)

| Check | Result |
| --- | --- |
| Dashboard and district CSV against the 35 state and union territory C-16 workbooks | 72,236 district/category rows and 216,708 counts compared. No differences in total, rural, or urban counts. |
| State and union territory profiles against the published C-16 state rows | 9,856 state/category rows and 29,568 counts match. The state and union territory populations also match all 105 corresponding Primary Census Abstract figures. |
| District sums against the national C-16 workbook | All 477 category totals match for total, rural, and urban residence. |
| Percentage denominators against the Primary Census Abstract | All 1,920 district population values match, covering 640 districts × 3 residence classes. |
| Script CSV against C-16 and the documented associations | All 16,705 joined rows match their source mother-tongue counts. |

The audit reads the published district rows from Excel columns H, K, and N. It independently reads total, rural, and urban population from the official Primary Census Abstract. Each displayed share divides the relevant count by the district population in the selected residence class. Positive shares below 0.01% display as **<0.01%**. A share has no value when the residence population is zero. [C-16 national workbook](https://censusindia.gov.in/nada/index.php/catalog/10191) · [Primary Census Abstract](https://censusindia.gov.in/nada/index.php/catalog/6191)

The writing-script view covers 36 named Census mother tongues and 15 scripts. The script counts are calculated from the linked C-16 categories. For example, Devanagari includes the named Hindi and Bhojpuri rows where present. It excludes the overlapping Hindi parent group. A named mother tongue associated with multiple scripts contributes to each applicable view. These figures measure reported mother tongues. Script usage and script literacy would require a separate source. [Linguistic Survey of India — Bihar](https://censusindia.gov.in/nada/index.php/catalog/45247) · [C-DAC script standardisation](https://cdac.gov.in/index.aspx?id=mlc_gist_standardisation)

The complete district and state profiles display all published C-16 rows, including named mother tongues, language-group totals, and residual categories. The State / UT toggle uses the 35 units in Census 2011 and shows larger markers at representative district-label locations on the official map. [Official map](https://censusindia.gov.in/nada/index.php/catalog/42561)

Run `python verify_atlas.py` from this folder to repeat the check using the official workbooks stored under `input`. [Audit script](verify_atlas.py) · [District data](district-language-counts.csv) · [Script association data](district-script-associations.csv)
