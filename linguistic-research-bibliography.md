# Linguistic geography and speech technology

Annotated starter bibliography for research connecting India's district-level language demography, GIS, digital linguistic atlases, and speech technology. Links lead to official data catalogs, publishers, institutional repositories, or author preprints.

## Census of India and district-level linguistic demography

| Source | Type | What it contributes |
| --- | --- | --- |
| [Census of India 2011, C-16 Population by Mother Tongue](https://censusindia.mha.gov.in/nada/index.php/catalog/10191) | Official data | Mother-tongue counts by sex and rural or urban residence, with district and finer geographic levels described in the catalog. |
| [Census of India 2011, C-16 General Note](https://censusindia.gov.in/nada/index.php/catalog/42458/download/46089/C-16_25062018.pdf) | Official methodology | Explains collection and classification of mother-tongue responses. Use alongside C-16 when interpreting aggregated categories. |
| [Census of India 2011, Language Atlas of India](https://censusindia.gov.in/nada/index.php/catalog/42561) | Official atlas | Reference for the cartographic presentation of India's language distributions. |
| [Census of India 2011, C-17 Bilingualism and Trilingualism, Andhra Pradesh](https://censusindia.gov.in/nada/index.php/catalog/10290/study-description) | Official data | Example of the companion table covering reported second and third languages. Check the geographic detail in the corresponding state release. |
| [Census of India, Language Division](https://censusindia.mha.gov.in/census.website/en/node/174) | Government research program | Starting point for the Linguistic Survey of India and related survey publications. |
| [The Census amid Language Politics](https://doi.org/10.1080/00856401.2023.2275444) | Journal article | Examines how census mother-tongue data were produced in Punjab between 1941 and 1971. |

Use the C-16 general note to interpret reported categories and join the counts to boundaries corresponding to the 2011 census geography. To map variation in pronunciation, vocabulary, or grammar, use geographically referenced dialect observations or recordings.

## Linguistic geography, dialect mapping, GIS, and digital atlases

| Source | Type | What it contributes |
| --- | --- | --- |
| [Gabmap](https://portal.clarin.nl/node/1917.html) | Research software | Upload and map dialect data, calculate linguistic distances, and explore clustering. |
| [Grieve, Speelman & Geeraerts, A Statistical Method for the Identification and Aggregation of Regional Linguistic Variation](https://www.cambridge.org/core/journals/language-variation-and-change/article/abs/statistical-method-for-the-identification-and-aggregation-of-regional-linguistic-variation/1137D3722BFE25B236BDF09E00E7E2CB) | Journal article | Uses spatial autocorrelation, factor analysis, and cluster analysis to identify regional patterns. |
| [Visualizing Map Data for Linguistics Using ggplot2](https://www.cambridge.org/core/journals/journal-of-linguistic-geography/article/visualizing-map-data-for-linguistics-using-ggplot2-a-tutorial-with-examples-from-dialectology-and-typology/369F9643F85781AAAC0096D6BD146215) | Journal tutorial | Reproducible R mapping examples using typological and dialect data. [Data and code](https://github.com/danaroemling/mapping-for-linguists). |
| [Employing Geographical Principles for Sampling in State of the Art Dialectological Projects](https://www.cambridge.org/core/journals/journal-of-linguistic-geography/article/employing-geographical-principles-for-sampling-in-state-of-the-art-dialectological-projects/BFEDCAF4E7B9785E89B837E36E804EFB) | Journal article | Geographic sampling strategies for dialect surveys. |
| [Spatial Analysis of Sub-regional Variation in Southern US English](https://www.cambridge.org/core/journals/journal-of-linguistic-geography/article/spatial-analysis-of-subregional-variation-in-southern-us-english/34BD333B2F6ACE907124FA242BAD7129) | Journal article | An example of combining a speech archive with GIS to study pronunciation patterns. |
| [Glottography, an Open-source Geolinguistic Data Platform](https://doi.org/10.5334/johd.459) | Journal article and platform | Platform for geographic language distributions and reusable map data. |
| [A Global and Interoperable Dataset of Linguistic Distributions Derived from the Atlas of the World’s Languages](https://www.nature.com/articles/s41597-025-05828-6) | Data article | An example of digitizing published linguistic distributions into interoperable spatial data. |
| [Forkel et al., Cross-Linguistic Data Formats](https://www.nature.com/articles/sdata2018205) | Journal article and specification | Practical model for representing and sharing languages, features, sources, and related tabular data. |

## Low-resource languages, ASR, speech corpora, and voice AI

| Source | Type | What it contributes |
| --- | --- | --- |
| [Javed et al., IndicSUPERB and Kathbath](https://ojs.aaai.org/index.php/AAAI/article/view/26521) | Conference paper and benchmark | Indian-language speech benchmarks, including ASR, with contributors reported across 203 districts. |
| [IndicVoices](https://aclanthology.org/2024.findings-acl.639/) | Conference paper and corpus | Field collection of diverse Indian speech, including spontaneous speech. Useful for planning speaker recruitment and elicitation. |
| [VAANI](https://arxiv.org/abs/2603.28714) | Preprint and corpus | Geographically grounded speech collection across India. Useful for linking speech coverage to geographic sampling. |
| [LAHAJA](https://www.isca-archive.org/interspeech_2024/javed24_interspeech.pdf) | Conference paper and benchmark | Hindi ASR evaluation across accents, using read and extempore speech. |
| [Effectiveness of Mining Audio and Text Pairs from Public Data for Improving ASR Systems for Low-Resource Languages](https://arxiv.org/abs/2208.12666) | Research paper and corpus | The Shrutilipi study uses public broadcast audio and text to create aligned training data. |
| [Ardila et al., Common Voice](https://aclanthology.org/2020.lrec-1.520/) | Conference paper and corpus | Crowdsourced multilingual speech collection and validation workflow. |
| [Conneau et al., FLEURS](https://arxiv.org/abs/2205.12446) | Research paper and benchmark | Multilingual speech evaluation with parallel read prompts. |
| [Pratap et al., Scaling Speech Technology to 1,000+ Languages](https://www.jmlr.org/beta/papers/v25/23-1318.html) | Journal article and models | Multilingual ASR, speech synthesis, and language identification at scale. |
| [IndicVoices-R](https://proceedings.nips.cc/paper_files/paper/2024/file/7dfcaf4512bbf2a807a783b90afb6c09-Paper-Datasets_and_Benchmarks_Track.pdf) | Conference paper and TTS corpus | Illustrates how an Indian-language ASR corpus can be adapted for multilingual text-to-speech. |

## Theses

| Source | Focus |
| --- | --- |
| [A Study of Telugu Regional and Social Dialects — A Prosodic Analysis](https://soas-repository.worktribe.com/output/410823/a-study-of-telugu-regional-and-social-dialects-a-prosodic-analysis) | SOAS thesis on regional and social variation in Telugu pronunciation and prosody. |
| [An Acoustic Analysis of Vowel Pronunciation in Swedish Dialects](https://research.rug.nl/en/publications/an-acoustic-analysis-of-vowel-pronunciation-in-swedish-dialects/) | University of Groningen dissertation on quantitative analysis of geographically distributed pronunciation data. |

For an India-focused atlas project, start with C-16 and the official Language Atlas for demographic coverage, the ggplot2 tutorial for reproducible mapping, and IndicVoices, VAANI, and LAHAJA for speech collection and accent evaluation.

