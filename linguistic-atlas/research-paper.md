# Mapping India’s reported mother tongues by district

## A reproducible digital atlas with rural–urban comparisons and a historical Telugu dialect layer

### Abstract

District-level maps can reveal language distributions that state summaries conceal, but their interpretation depends on how linguistic categories and administrative geography are defined. We develop a digital linguistic atlas of the 2011 Census of India using 35 state and union territory releases of the C-16 Population by Mother Tongue table. The atlas organizes 72,236 published records for all 640 census districts by district code and exposes 477 census categories through separate views for language groups, named mother tongues, and residual categories. Users can compare reported counts and population shares across total, rural, and urban residence categories. The source tables reconcile to 1,210,854,977 residents. A Telugu case study illustrates the effect of changing denominators. The atlas uses the official Census Language Atlas Map 1 as its administrative reference. The atlas provides a district-level CSV, a reproducible build, and workbook-level provenance. The resulting framework supports descriptive geolinguistics and can inform recruitment for low-resource speech corpora.

**Keywords** — linguistic geography, Census of India, digital linguistic atlas, GIS, mother tongue, Telugu dialects, rural–urban demography, speech corpora

## 1. Introduction

A state may contain districts with contrasting language distributions, and an apparently concentrated mother tongue may have very different rural and urban shares within the same district. A district atlas addresses these comparisons if it makes both the count and its denominator visible. The Census of India’s *Language Atlas* supplies an official cartographic reference. The present study complements it with interactive selection of published C-16 categories, district rankings, explicit rural–urban denominators, and downloadable row-level data. [Census Language Atlas](https://censusindia.gov.in/nada/index.php/catalog/42561)

Digitizing dialect data also requires decisions about what to map. Quantitative dialectology measures the spatial distribution of linguistic features and can examine clustering or transition zones. Historical classifications may instead associate named regions with administrative districts. A map may legitimately display both kinds of evidence when the source, unit of observation, and meaning of each layer are explicit. We ask three questions. Can published C-16 district counts be assembled consistently for the whole country? How does the interpretation of selected distributions change with counts, shares, and residence classes? What evidence is needed to report district-level counts for individual dialects? [Grieve, Speelman & Geeraerts, 2011](https://research.aston.ac.uk/en/publications/a-statistical-method-for-the-identification-and-aggregation-of-re/) · [Roemling, Winter & Grieve](https://doi.org/10.1017/jlg.2024.11)

## 2. Sources and methods

### 2.1 Census categories and study units

The primary sources are the 35 state and union territory C-16 workbooks for the 2011 census. Each workbook supplies administrative identifiers, census mother-tongue codes and labels, and counts by residence and sex. This study uses counts for all persons, retains district rows, and uses the state rows for reconciliation. The original six-digit codes identify both parent groups and their published component categories. A code ending in `000` is treated as an aggregate. Codes ending in `999` are treated as residuals within a parent group. Other codes identify named mother tongues. The all-India aggregate code for “Others” is retained in the aggregate view and in district population denominators. Separate display of parent and component categories prevents double counting. Census labels and classifications are interpreted in the context of the Census General Note. [C-16 national catalog](https://censusindia.gov.in/nada/index.php/catalog/10191) · [Example state workbook](https://censusindia.gov.in/nada/index.php/catalog/10193) · [C-16 General Note](https://censusindia.gov.in/nada/index.php/catalog/42458/download/46089/C-16_25062018.pdf)

The atlas displays Map 1, *Administrative Divisions 2011*, from the official Census *Language Atlas of India* (printed page 3, PDF page 18). The vector reproduction retains the Census boundaries, labels, insets, and legend. A selectable marker links each C-16 district code to its printed label or symbol. Marker colors show the selected Census count or population share. The 2011 Andhra Pradesh workbook includes districts later assigned to Telangana. [Official Census atlas](https://censusindia.gov.in/nada/index.php/catalog/42561)

### 2.2 Measures and validation

For a category *c*, district *d*, and residence class *r*, the speaker count is the published C-16 value. The population share is that count divided by the sum of the published **aggregate** categories for the same district and residence class. A zero residence denominator leaves the share undefined. An absent category row is displayed as absent in the atlas rather than silently filled. We checked district/category key uniqueness, verified that total equals rural plus urban for all retained records, and reconciled district totals to the corresponding state or territory records by category. Across all 477 categories, the district sums also match the national workbook separately for total, rural, and urban counts. The CSV retains source records and coded labels so that comparisons can be reproduced.

### 2.3 Official dialect evidence

The Census C-16 publication supports counts for the named mother tongues and categories it tabulates. A district-level dialect count requires an official publication that identifies the variety, district, and counted population. The Census Language Division?s Linguistic Survey of India describes languages and mother tongues through survey studies. Such descriptions can document local usage, while population counts require compatible enumeration records. In this study, finer Telugu dialects remain outside the count tables because no separate district-level enumeration for those dialects was established from the official sources reviewed. [C-16 General Note](https://censusindia.gov.in/nada/index.php/catalog/42458/download/46089/C-16_25062018.pdf) ? [Census Language Division](https://censusindia.gov.in/census.website/en/node/174)

### 2.4 Writing-script associations

The atlas links selected named C-16 mother tongues to documented writing scripts from government sources. The Linguistic Survey of India’s Bihar volume documents Devanagari for Hindi, Bhojpuri, Maithili and Magadhi/Magahi. It also records historical use of Kaithi for Bhojpuri and Magahi, and Kaithi and Tirhuta for Maithili. The script views sum named C-16 counts only, so the broader Census Hindi group is excluded from the script sums. When a named mother tongue is associated with multiple scripts, its returns appear in each applicable view. Cross-script totals overlap, and historical-only associations are displayed in the district detail without entering the sums. Census C-16 records mother tongue and therefore does not measure the number of people who read, write, or prefer a given script. [Linguistic Survey of India — Bihar](https://censusindia.gov.in/nada/index.php/catalog/45247) · [C-DAC script standardisation](https://cdac.gov.in/index.aspx?id=mlc_gist_standardisation)

## 3. Results

The integrated data contain **72,236 published district/category rows** across **640 districts**. The **477 codes** consist of **122 aggregate codes** including the general “Others” category, **270 named mother-tongue codes**, and **85 within-language residual codes**. The district denominators sum to **1,210,854,977 residents**, comprising **833,748,852 rural** and **377,106,125 urban** residents. This coverage refers to published census categories and the 2011 enumeration geography.

The distinction between parent and component codes materially affects the results. The Telugu aggregate (`021000`) includes **81,127,740** people, while the named Telugu entry (`021046`) includes **80,912,459**. Bhojpuri (`006102`), published as a named mother tongue under the Census Hindi aggregate, totals **50,579,447** through the district workbook rows. Purba Champaran records **4,215,755** Bhojpuri mother-tongue returns. Gondi’s aggregate (`044000`) totals **2,984,453**, with the largest district count in Betul (**436,187**) and the second largest in Dakshin Bastar Dantewada (**342,362**). Dakshin Bastar Dantewada has a higher Gondi population share, about **64.2%** versus **27.7%** in Betul. The two ranking measures therefore answer different questions about the same distribution.

**Table 1. Telugu aggregate by district and residence, selected 2011 districts.** Shares use the corresponding district and residence denominator. The five districts illustrate contrasting residential patterns and do not constitute a representative sample.

| 2011 district | Total count | Total share | Rural count | Rural share | Urban count | Urban share |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Adilabad | 1,627,188 | 59.36% | 1,124,797 | 56.78% | 502,391 | 66.08% |
| Hyderabad | 1,709,474 | 43.35% | 0 | — | 1,709,474 | 43.35% |
| Visakhapatnam | 3,930,506 | 91.61% | 2,042,742 | 90.60% | 1,887,764 | 92.72% |
| Guntur | 4,286,073 | 87.69% | 2,920,962 | 90.29% | 1,365,111 | 82.60% |
| Anantapur | 3,339,675 | 81.83% | 2,507,358 | 85.42% | 832,317 | 72.65% |

In Adilabad the urban share exceeds the rural share by about 9.3 percentage points. In Anantapur the rural share exceeds the urban share by about 12.8 points. The rural share for Hyderabad is undefined because its C-16 district denominator for rural residence is zero. The interactive district detail panel makes these distinctions visible alongside the maps.

**Figure 1. Official administrative map and district explorer.** Map 1 shows the administrative divisions of India in 2011. Select a Census category, residence class, and measure to change the district marker colors and see the ten highest positive district values. Select a marker to inspect the district’s counts. [Open the atlas](index.html)

In Patna district, for example, the four named returns for Magadhi/Magahi (2,705,883), Hindi (2,555,331), Bhojpuri (155,919), and Maithili (72,164) total 5,489,297. These counts can be viewed under Devanagari because the survey documents the four associations. The atlas also includes other documented Devanagari-linked categories present in the district. [Bihar C-16 workbook](https://censusindia.gov.in/nada/index.php/catalog/10196)

## 4. Discussion

The contribution is the integration of three operations in one auditable artifact. First, coded district workbooks can be selected and compared nationally without merging entries that have similar labels. Second, users can switch between population share and absolute counts while preserving the relevant rural or urban denominator. Third, the explorer places the official administrative map alongside district charts and retains direct links to the published source of each result. The published C-16 hierarchy is retained to support comparison with Census products. Extensions that combine community or archival datasets could use a standard such as CLDF and document any crosswalk to external identifiers, with provenance for multiple or ambiguous matches. [Forkel et al., 2018](https://www.nature.com/articles/sdata2018205) · [Ranacher et al., 2026](https://doi.org/10.5334/johd.459)

For speech-corpus design, districts and residence classes provide candidate recruitment strata. A follow-on study could compare the atlas with consented corpus metadata for speaker counts, recorded hours, language variety, residence, and transcription quality. Sampling should document provenance and include speakers of smaller categories and underrepresented varieties. For ASR, an evaluation could use speaker-disjoint partitions, report word and character error rates by variety and residence where samples suffice, and disclose uncertainty and sample sizes. Accent benchmarks such as LAHAJA illustrate the value of variation-focused evaluation. Kathbath, IndicVoices, and VAANI provide examples of geographically informed corpus development. No speech model or recruiting exercise is evaluated in the present study. [IndicSUPERB](https://ojs.aaai.org/index.php/AAAI/article/view/26521) · [IndicVoices](https://aclanthology.org/2024.findings-acl.639/) · [LAHAJA](https://www.isca-archive.org/interspeech_2024/javed24_interspeech.pdf) · [VAANI](https://arxiv.org/abs/2603.28714)

## 5. Limitations and conclusion

C-16 counts reported mother tongue in 2011. A share represents that census response within an administrative population, which limits inference about multilingual repertoires, present-day usage, or speech variation within districts. The areas shaded by the map are administrative districts. Smaller linguistic communities may be dispersed within a district, and dialect features may cross district borders. Finer dialect coverage would require official district-level tabulations identifying the varieties or further published fieldwork for descriptive coverage. The atlas covers rural and urban residence within districts. Village, town, and subdistrict mapping would require a separate code join and geographic validation.

The atlas brings all 640 Census 2011 districts into a common view while preserving distinct census categories and the official 2011 map. It gives researchers a reproducible basis for comparing reported mother-tongue distributions and identifying places where additional dialect or speech data would improve coverage.

## Data and code availability

- [District data CSV](district-language-counts.csv) contains district and category codes, labels, total/rural/urban counts, residence denominators, and an official workbook record URL per row.
- [District script associations CSV](district-script-associations.csv) pairs named mother-tongue counts with each documented script and its source. Rows for different scripts can describe the same Census returns.
- [Interactive atlas](index.html) runs locally in a browser. [Build script](build_atlas.py) regenerates the CSV and atlas from the C-16 workbooks and boundary inputs.
- Input workbooks are the C-16 catalog records numbered 10192–10226 and the national verification workbook numbered 10191, saved locally by catalog number under `input`. The map artwork, `census-map-1.svg`, reproduces PDF page 18 of the official atlas. The `map-1-district-hotspots.json` file stores the district marker positions. [Official map source](https://censusindia.gov.in/nada/index.php/catalog/42561)

## References

- Office of the Registrar General & Census Commissioner, India. *Census of India 2011. C-16 Population by mother tongue*, state and union territory tables and General Note. [Catalog](https://censusindia.gov.in/nada/index.php/catalog/10191) · [General Note](https://censusindia.gov.in/nada/index.php/catalog/42458/download/46089/C-16_25062018.pdf)
- Office of the Registrar General & Census Commissioner, India. (2022). *Census of India 2011. Language Atlas of India*. [Official atlas](https://censusindia.gov.in/nada/index.php/catalog/42561)
- Office of the Registrar General & Census Commissioner, India. *Language Division and Linguistic Survey of India*. [Government survey programme](https://censusindia.gov.in/census.website/en/node/174)
- Forkel, R., et al. (2018). Cross-Linguistic Data Formats, advancing data sharing and re-use in comparative linguistics. *Scientific Data, 5*, 180205. [Article](https://doi.org/10.1038/sdata.2018.205)
- Grieve, J., Speelman, D., & Geeraerts, D. (2011). A statistical method for the identification and aggregation of regional linguistic variation. *Language Variation and Change, 23*(2), 193–221. [Article](https://research.aston.ac.uk/en/publications/a-statistical-method-for-the-identification-and-aggregation-of-re/)
- Javed, T., et al. (2023). IndicSUPERB. A speech processing universal performance benchmark for Indian languages. *Proceedings of the AAAI Conference on Artificial Intelligence*. [Paper](https://ojs.aaai.org/index.php/AAAI/article/view/26521)
- Javed, T., et al. (2024). IndicVoices. Towards building an inclusive multilingual speech dataset for Indian languages. *Findings of the Association for Computational Linguistics: ACL 2024*. [Paper](https://aclanthology.org/2024.findings-acl.639/)
- Javed, T., et al. (2024). LAHAJA. A robust multi-accent benchmark for evaluating Hindi ASR systems. *Interspeech 2024*. [Paper](https://www.isca-archive.org/interspeech_2024/javed24_interspeech.pdf)
- Pulikodan, S., et al. (2026). VAANI. Capturing the language landscape for an inclusive digital India. *arXiv preprint*. [Paper](https://arxiv.org/abs/2603.28714)
- Ranacher, P., et al. (2026). Glottography. An open-source geolinguistic data platform for mapping the world’s languages. *Journal of Open Humanities Data, 12*, 47. [Article](https://doi.org/10.5334/johd.459)
- Roemling, D., Winter, B., & Grieve, J. Visualizing map data for linguistics using ggplot2. A tutorial with examples from dialectology and typology. *Journal of Linguistic Geography*. [Article](https://doi.org/10.1017/jlg.2024.11)
