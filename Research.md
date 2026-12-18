# PartWitness · evidence review and novelty audit

18 December 2026. Structured abstract review, not a systematic full-text review. Search window 1 December 2021 through 18 December 2026. Earlier foundations and undated products are considered separately.

## Reproduction

OpenAlex /works, search each literal query below with filter from_publication_date:2021-12-01,to_publication_date:2026-12-18 and per_page=25, default relevance. Retain DOI records with abstracts addressing the task, operational assumptions or evaluation. Exclude unrelated domains without a transferable method, redundant records and missing abstracts. Dates follow OpenAlex, which may index online-first versions. Preprints and repository records are not assumed peer reviewed. All limitations and proposed tests are reviewer interpretations except where explicitly attributed to authors.

['aircraft spare parts inventory pooling','inventory allocation product substitution stockout','bipartite matching augmenting paths maximum matching','dialogue contradiction detection consistency','action item detection meeting summarization','factual consistency dialogue summarization','maintenance work orders text classification']

## Selected publications

### [On the Integration of Additive Manufacturing for Aircraft Spare Parts Inventory Control](https://doi.org/10.21203/rs.3.rs-2113133/v1)
Youssef Abidar, Amin Chaabane (2022) · [Index record](https://openalex.org/W4308102019)

Additive manufacturing changes how aircraft spares can be supplied. The allocation guidelines concern procurement. Here stock is fixed and an extra unit may be impossible to manufacture.

### [Classifying MRP Strategy of Aircraft Spare Parts Using Supervised Machine Learning](https://doi.org/10.1016/j.procs.2024.03.029)
Nafiurridha, Achmad Choiruddin (2024) · [Index record](https://openalex.org/W4396220541)

Supervised classification assigns MRP strategies to parts. A planning class cannot authorize a substitution. Keep eligibility as an explicit human input.

### [Research on Civil Aircraft Spare Parts Pooling Evolutionary Game based on Supervision and Incentive Mechanism](https://doi.org/10.4108/eai.2-6-2023.2334670)
Yicong Qin, Rui Wang, Mingyu Zhao, Tongtong Zhou, Z. Zhang (2023) · [Index record](https://openalex.org/W4385895757)

An evolutionary game models incentives for pooling. A shared pool is an assumption in this app. Cross-operator permissions could shrink the feasible set.

### [Stable Spare Parts Pooling for Military Systems](https://doi.org/10.1002/nav.70112)
Loe Schlicher, Marco Slikker, Willem L. van Jaarsveld (2026) · [Index record](https://openalex.org/W4289283417)

Cooperative games and Markov decisions examine stability under sharing policies. A maximum fill today can consume tomorrow’s reserve. Add protected inventory before operational use.

### [Spare parts management in the aviation maintenance industry: A Literature Review](https://doi.org/10.1016/j.procs.2026.02.332)
Margarida Brito, Duarte Dinis, Ana Letícia Farias Barroso (2026) · [Index record](https://openalex.org/W7140082700)

A review maps maintenance and spare-demand planning. Authors identify scope to relate maintenance demand to inventory. Our job list supplies that link manually for one instant.

### [Optimal Inventory Allocation for Indifferent Goods Under Dynamic Substitution](https://doi.org/10.1287/opre.2025.2228)
Ziyan Zhou, Tong Wang, Jingwei Zhang (2026) · [Index record](https://openalex.org/W7151345132)

Allocation under dynamic substitution exploits symmetry among interchangeable products. Asymmetric eligibility is central here. The snapshot objective ignores future arrivals.

### [Omni-channel inventory management of perishable products under transshipment and substitution](https://doi.org/10.1016/j.ijpe.2023.109089)
Lena Silbermayr, Martin Waitz (2023) · [Index record](https://openalex.org/W4388209081)

Two-location modeling relates transshipment to substitutions. Our alternative codes have no location or lead time. A unit elsewhere could make a displayed repair infeasible.

### [Demand Estimation with Unobserved Stockout Substitution: Exact Likelihood Maximization](https://doi.org/10.48550/arxiv.2610.34547)
Chenhao Wang, Hansheng Jiang, Ningyuan Chen (2026) · [Index record](https://openalex.org/W7223924236)

Likelihood estimation infers demand when stockouts are hidden. Our proof assumes complete observed demand. Lost requests would invalidate its operational interpretation.

### [A Faster Combinatorial Algorithm for Maximum Bipartite Matching](https://doi.org/10.1137/1.9781611977912.79)
Julia Chuzhoy, Sanjeev Khanna (2024) · [Index record](https://openalex.org/W4390575960)

Combinatorial maximum matching improves asymptotic performance. Our short augmenting searches target inspectability at 40 jobs. Benchmark a faster solver before raising limits.

### [A Bidirectional GPU Algorithm for Computing Maximum Matchings in Bipartite Graphs](https://doi.org/10.1109/ipdps64566.2025.00034)
Anju Mongandampulath Akathoott, Martin Burtscher (2025) · [Index record](https://openalex.org/W4412610740)

Bidirectional GPU matching addresses long path searches at scale. Hardware speed does not establish planner comprehension. Our evaluation covers small instances only.

### [Scalable Auction Algorithms for Bipartite Maximum Matching Problems](https://doi.org/10.4230/lipics.approx/random.2023.28)
Quanquan C. Liu, Yiduo Ke, Samir Khuller (2023) · [Index record](https://openalex.org/W4384808009)

Auction algorithms address parallel matching. Compare solution cardinality separately from running time. Approximate fills alone would not prove unavoidable shortage.

## Foundational work outside the date window

- P. Hall (1935), [On Representatives of Subsets](https://doi.org/10.1112/jlms/s1-10.37.26). Distinct representatives exist exactly when every subfamily has enough candidates. Here a job is a set of compatible physical units. The displayed deficit is a witness of failure of this condition. The theorem establishes feasibility, leaving replenishment policy to the planner.
- J. Hopcroft and R. Karp (1973), [An n^5/2 Algorithm for Maximum Matchings in Bipartite Graphs](https://doi.org/10.1137/0202019). Phased augmentation is a scalable alternative. Our single-path recursion is simpler and slower asymptotically. Neither objective encodes urgency.

Search log supplement, 18 December 2026: Hall 1935 on representatives of subsets DOI, Hopcroft Karp 1973 algorithm maximum matchings DOI.

## Implementation comparison

Product pages are undated unless stated, accessed or screened via indexed descriptions on the review date. A gap means the cited evidence does not establish a capability. It does not mean the product lacks it.

|Source|Documented scope|Gap and proposed check|Remaining limitation|
|---|---|---|---|
|[OASES](https://www.oases.aero/aviation-materials-management/)|Materials availability|Show a deficient set for the sample|No ERP sync|
|[SAP](https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/0b55697274b740fabef298b0216bd3ad.html)|Alternative confirmation|Enumerate each successful single-unit repair|No sourcing policies|
|[Odoo](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/shipping_receiving/reservation_methods.html)|Reservation timing|Compare with maximum simultaneous fill|No reservation lifecycle|
|[dunkelstern](https://github.com/dunkelstern/inventory)|Visual parts inventory|Test constrained job allocation|No physical bin tracking|
|[NetworkX](https://networkx.org/documentation/stable/reference/algorithms/generated/networkx.algorithms.bipartite.matching.hopcroft_karp_matching.html)|Maximum bipartite matching|Present shortage group plus repair simulations|Same mathematical objective|
|[EP1340175A1](https://patents.google.com/patent/EP1340175A1/en)|Order fulfillment patent publication|Compare shortage explanation scope|No patent claim analysis|

## Post-build finding

The sample covers three jobs versus two by first fit. Door and Panel compete for a single C and adding C or D restores full coverage. The 135 exhaustive comparisons check cardinality, not novelty. Hall deficiency and augmenting paths are established methods. The useful contribution is the combined proof and repair report.
Rating: incrementally improved relative to the broader field, meaningfully improved only over the narrow baseline. No exact workflow match established within this screen. Insufficient evidence for a stronger novelty claim or legal clearance. The original selection threshold is therefore not independently confirmed.
Additional web searches: site:github.com maximum matching Hall violator deficiency certificate, site:patents.google.com conversation contradiction detection statements, site:devpost.com contradictions project meeting decisions conflict detection. The original search log below includes unverified discovery links, not accepted publications.
## Original screening record (historical, superseded by the findings above)
# Screening · 18 Dec 2026
Problem pool: substitute part shortages, disputed handovers, QA fixture reduction, flaky tests, build cycles, API retries, duplicate invoices, vendor deduplication, calibration conflicts, rotable forecasts, approval deadlocks, schema drift, late events, owner extraction, complaint redaction, warehouse picks, permit queues, library holds, retention conflicts, contract exceptions.
Avoid overlap with existing QA/rules/routing projects, generic queues and forecasting without data. Shortlist scored in brief order. Company ratings /10 in priority order weighted 30/25/20/15/10 then doubled. Estimates based on role mix, not hiring data.

|Candidate|Companies|Components|Total|
|---|---|---|---|
|Parts|9 10 9 4 9|16 17 14 13 9 9 5 4|87|
|Shift|8 9 8 10 8|15 16.9 13 13 9 8 4 4|82.9|
|Approval cycles|9 6 8 3 8|9 14.1 13 10 8 7 5 4|70.1|
|Contract exceptions|8 6 7 9 7|9 14.7 10 11 8 7 3 3|65.7|

Parts fits aviation inventory and backend roles. Shift adds language evaluation. Approval cycles reduce to standard graph checks. Contracts are difficult to label.

## Pre-build comparison
|Observed|Gap inferred from descriptions|Proposed improvement and test|Limit|
|---|---|---|---|
|OASES stock control, Odoo reservation, SAP substitution|Allocation alone does not explain shortages|Prove a group has too few compatible units and simulate each extra part|Snapshot only|
|Fair matching research|Different objective|Compare fills against greedy|No priority|
|Otter, Fireflies task capture and evidence-linked GitHub extractor|A linked task alone can hide disputes|Group opposing evidence by ticket and compare keyword detection|Explicit IDs|
|TofuEval dialogue factuality|Evaluation alone does not resolve handover ambiguity|Preserve both sources for review|Human judgement|

Meaningfully improved relative to first-fit and simple task lists. No exact equivalent established in screened excerpts. Product-wide differentiation unproven. All limitations inferred.

## Web search log and discovery bibliography
December 2021–December 2026 target plus foundations. Screen for allocation, extraction and verification. Links for follow-up, not full-text reviews. Author and date verification incomplete.

### Kaar Infotech careers, OASES aviation inventory, Artizent software, HashedIn engineering
- KAAR Infotech - Careers — <https://www.kaarinfotech.com/careers.php>
- Aviation Materials Management Software | Aircraft Inventory Management | OASES — <https://www.oases.aero/aviation-materials-management/>
- Software & Product Engineering | Artizent — <https://www.artizent.com/services/software-product-engineering>
- Deloitte Agrees to Acquire HashedIn Technologies, a Leading Cloud Native Software Engineering and Product Development Boutique — <https://www.prnewswire.com/news-releases/deloitte-agrees-to-acquire-hashedin-technologies-a-leading-cloud-native-software-engineering-and-product-development-boutique-301185765.html>

### aircraft spare parts allocation pooling shortages research 2022 2023 2024 2025 DOI
- Bombardier Aftermarket Demand Forecast with Machine Learning — <https://pubsonline.informs.org/doi/10.1287/inte.2023.1164>
- Stock reallocation policy for repairable service parts in case of supply disruptions due to extreme weather events — <https://research-information.bris.ac.uk/en/publications/stock-reallocation-policy-for-repairable-service-parts-in-case-of/>
- Stock reallocation policy for repairable service parts in case of supply disruptions due to extreme weather events — <https://www.sciencedirect.com/science/article/abs/pii/S0925527322003255>
- The Influence of Repair Quality on Aircraft Spare Part Demand Variability — <https://www.mdpi.com/2226-4310/10/8/731>
- Bombardier Aftermarket Demand Forecast with Machine Learning — <https://ouci.dntb.gov.ua/en/works/4On01Ez7/>
- Closed Loop Airline Rotable Component Float Availability and Control: A Case Study — <https://trid.trb.org/View/2047572>

### bipartite matching fair allocation scarce resources Hall theorem site:arxiv.org
- Group-level Fairness Maximization in Online Bipartite Matching — <https://arxiv.org/abs/2011.13908>
- Diverse Weighted Bipartite b-Matching — <https://arxiv.org/abs/1702.07134>
- 4　　　　　　　　　　　　　　　　 WARUT SUKSOMPONG — <https://arxiv.org/pdf/1806.00218#page=4>
- **Theorem 3.2.** Let \(m=\ome — <https://arxiv.org/pdf/1806.00218#page=6>
- Pareto-Optimal Linear Programming — <https://arxiv.org/pdf/2509.18073#page=6>
- The Complexity of Finding Fair Many-to-One Matchings — <https://arxiv.org/abs/2206.06988>

### inventory reservation alternative parts SAP oracle Odoo dynamics substitutions ATP
- Reservation methods — Odoo 18.0 documentation — <https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/shipping_receiving/reservation_methods.html>
- Third-Party Order Processing (CA-ATP-TPO) | SAP Help Portal — <https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/7b24a64d9d0941bda1afa753263d9e39/5d08deb8dc964d43b7114689610afae7.html>
- Advanced Available-to-Promise (aATP) | SAP Help Portal — <https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/dde130dd4dc7412cb87d16a4edb6679d.html>
- Alternative-Based Confirmation in Sales Orders | SAP Help Portal — <https://help.sap.com/docs/SAP_S4HANA_CLOUD/a376cd9ea00d476b96f18dea1247e6a5/0b55697274b740fabef298b0216bd3ad.html>
- Advanced Available-to-Promise (aATP) | SAP Help Portal — <https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/1346535cf2bc410db7215ae85d8e7534.html?locale=en-US>
- Apps for Alternative-Based Confirmation (ABC) | SAP Help Portal — <https://help.sap.com/docs/SAP_S4HANA_ON-PREMISE/f132c385e0234fe68ae9ff35b2da178c/9d1fb664e74b4f5da62e8c8889c3d279.html>

### site:arxiv.org action item extraction meetings commitments email 2022 2023 2024
- CommunityClick: Capturing and Reporting Community Feedback from Town Halls to Improve Inclusivity — <https://arxiv.org/pdf/2009.09053#page=8>
- Microsoft Word - JDEfinal.doc — <https://arxiv.org/pdf/1206.6161#page=6>
- 2022), 8. (Ferruz, Schmidt, and Höcker 2022), 9. (Ferruz, Schmidt, and Höcker 2022), (Zhang et al. 2024), 10. (Oliveira, Pedrini, and Dias 2023), (Abramson et al. 2024), (II) clinical documentation and information extraction 11. (Gérardin et al. 2023), 12. (Lentzen et al. 2022), 13. (Y. Li et al. 2022), 14. (Moon, He, and Liu 2022), 15. (S. H. Oh, Kang, and Lee 2022), 16. (Searle et al. 2023), 17. (Sivarajkumar and Wang 2022), 18. (Solarte-Pabón et al. 2023), 19. (Wei et al. 2022), 20. (Yogarajan et al. 2021), (III) diagnostic assistance 21. (Azizi, Hier, and Wunsch li 2022), 22. (S. Chen et al. 2023), 23. (X. Chen et al. 2022), 24. (Dhinagar et al. 2023), 25. (Dong et al. 2023), 26. (Garaiman et al. 2023), 27. (Hosain et al. 2022), 28. (D. Hu et al. 2022), 29. (Mo et al. 2023), 30. (Zhou et al. 2023), (IV) medical imaging and radiology interpretation 31. (Balouch and Hussain 2023), 32. (Bhattacharya, Jain, and Prasanna 2022), 33. (Chaudhari et al. 2022), 34. (Jacenkow, O’Neil, and Tsafaris 2022), 35. (J. Li et al. 2022), 36. (Moezzi et al. 2022), 37. (Mohsan et al. 2023), 38. (Nimalsiri et al. 2023), (V) clinical decision support 39. (J. Feng, Shaib, and Rudzicz 2020), 40. (W. Hu and Wang 2022), 41. (G. Huang 2022), 42. (Meng et al. 2021), 43. (Wang et al. 2023), (Renc et al. 2024), (VI) medical coding and billing 44. (L. Liu et al. 2022), 45. (López-García et al. 2023), 46. (Ng, Santos, and Rei 2023), 47. (Shang et al. 2019), 48. (Tchouka et al. 2023), (VII) drug design and molecular representation 49. (Bagal et al. 2022), 50. (Fabian et al. 2020), (Mendez-Lucio et al. 2024), 51. (K. Huang et al. 2021), 52. (H. Li, Zhao, and Zeng 2022), 53. (Rong et al. 2020). — <https://arxiv.org/pdf/2310.00795#page=21>
- [38] Oishi, K., Hashizume, Y., Nakao, T., & Kashima, K. (2025). Extraction of implicit field cost via inverse optimal Schrödinger bridge. SICE Journal of Control, Measurement, and System Integration, 18(1), 2490332. https://doi.org/10.1080/18824889.2025.2490332 — <https://arxiv.org/pdf/2509.03824#page=37>
- GUIAuditor: Enabling Post-hoc Child Safety Forensics via Action-Guided GUI Provenance on Mobile Devices — <https://arxiv.org/pdf/2609.28205#page=26>

### site:arxiv.org grounding evidence factual consistency summarization dialogue 2025 2026
- TofuEval: Evaluating Hallucinations of LLMs on Topic-Focused Dialogue Summarization — <https://arxiv.org/abs/2402.13249>
- Exploring the Factual Consistency in Dialogue Comprehension of Large Language Models — <https://arxiv.org/abs/2311.07194>
- Factual Dialogue Summarization via Learning from Large Language Models — <https://arxiv.org/abs/2406.14709>
- Cross-platform epistemic verification for improving factual reliability in AI-generated news summarization — <https://arxiv.org/abs/2608.05302>
- An Empirical Survey on Long Document Summarization: Datasets, Models and Metrics — <https://arxiv.org/pdf/2207.00939#page=24>
- PlainQAFact: Retrieval-augmented Factual Consistency Evaluation Metric for Biomedical Plain Language Summarization — <https://arxiv.org/pdf/2503.08890#page=2>

### action items meeting follow up transcripts Otter Fireflies Teams Zoom Asana
- Real-Time Meeting Notes, Action Items & Transcripts | Fireflies.ai — <https://fireflies.ai/product/real-time>
- Otter Meeting Workflow: Prep, Coach & Follow Up | Otter.ai — <https://otter.ai/meeting-workflow>
- AI Action Item Generator | Extract Tasks from Meetings — <https://screenapp.io/features/ai-action-item-generator>
- AI Action Items: Extract & Route Tasks [2026] — <https://fireflies.ai/blog/ai-action-items>
- How to Effectively Manage Action Items | Otter.ai — <https://otter.ai/blog/action-item-management>
- What Are Action Items and How to Write Them? — <https://fireflies.ai/blog/what-are-action-items>

### github devpost student project inventory alternative parts matching shortage certificate
- KitBridge | Devpost — <https://devpost.com/software/kitbridge-5tnpj2>
- GitHub - Fady-Fawzy/CURT_Final_Submission · GitHub — <https://github.com/Fady-Fawzy/CURT_Final_Submission>
- SMART-INV | Devpost — <https://devpost.com/software/smart-inv>
- Kitline | Devpost — <https://devpost.com/software/kitline>
- GitHub - dunkelstern/inventory: Visual inventory management system for small parts · GitHub — <https://github.com/dunkelstern/inventory>
- Inventory Management System - Stardance — <https://stardance.hackclub.com/projects/44689>

### site:patents.google.com substitute parts allocation shortage orders
- System and method for ensuring order fulfillment — <https://patents.google.com/patent/EP1340175A1/en>
- System and method for ensuring order fulfillment — <https://patents.google.com/patent/US20020188499>
- Method for planning parts demand coverage based on variable percentage of substitution parts — <https://patents.google.com/patent/US20080114640A1/en>
- Alternative Method for Multi-objective Constrained Materials Oriented to Production Plan Change — <https://patents.google.com/patent/CN103268538A/en>
- Production management system and alternative BOM configuration development method and program — <https://patents.google.com/patent/JP5244662B2/en>
- Display control method, recording medium, and display control device — <https://patents.google.com/patent/US20250238856A1/en>

### github devpost student project meeting action items evidence transcript owners
- GitHub - Henry2513/MeetingActionAgent: Dual-agent meeting minutes assistant built with HelloAgents — extracts, reviews, and traces action items from meeting transcripts. Course graduation project, merged upstream via datawhalechina/hello-agents#765. · GitHub — <https://github.com/Henry2513/MeetingActionAgent>
- Meeting-to-Momentum | Devpost — <https://devpost.com/software/meeting-to-momentum-b24y9j>
- GitHub - minhal-coding/ai-meeting-action-extractor: Evidence-linked meeting analysis with FastAPI, Pydantic, provider abstraction, human review, and a synthetic demo. · GitHub — <https://github.com/minhal-coding/ai-meeting-action-extractor>
- GitHub - hrutishaa/meetingmind: Meeting transcripts to action items (owners, due dates) + team analytics and SQL KPIs. Live transcription demo in the browser. · GitHub — <https://github.com/hrutishaa/meetingmind>
- Meeting-to-action | Devpost — <https://devpost.com/software/meeting-to-action>
- Meeting-to-Action Agent | Devpost — <https://devpost.com/software/meeting-to-action-agent-vwcenz>

### site:patents.google.com meeting action items transcript commitments extraction


### aircraft maintenance spare parts shortage site:sciencedirect.com 2026
- Spare parts management in the aviation maintenance industry: A Literature Review — <https://www.sciencedirect.com/science/article/pii/S1877050926004539>
- Task-level causal effects of maintenance staffing shortages on aircraft-on-ground (AOG) and reliability — <https://www.sciencedirect.com/science/article/abs/pii/S0739885925001842>
- Dual sourcing models with stock-out dependent substitution — <https://www.sciencedirect.com/science/article/pii/S0377221723003156>
- Integrated Multi-Period Aircraft Engine Maintenance Planning Using a hybrid Branch-and-Price and ALNS Framework — <https://www.sciencedirect.com/science/article/pii/S0925527326003877>
- Synergy of airline and maintenance service provider in aircraft maintenance routing — <https://www.sciencedirect.com/science/article/abs/pii/S0967070X25000873>
- Cyber-physical internet shipment execution protocols for aviation maintenance, repair and overhaul intralogistics — <https://www.sciencedirect.com/science/article/abs/pii/S036083522500422X>

### site:arxiv.org meeting summarization action detection evidence span 2026
- Retrieved-Span Training for Efficient Query-Focused Meeting Summarization on QMSum — <https://arxiv.org/abs/2609.25028>
- What's Wrong? Refining Meeting Summaries with LLM Feedback — <https://arxiv.org/abs/2407.11919>
- Tracing Whose Voices Survive AI Summarization: An Evidence-Linked Audit Interface for Civic Synthesis — <https://arxiv.org/abs/2611.36194>
- What's under the hood: Investigating Automatic Metrics on Meeting Summarization — <https://arxiv.org/abs/2404.11124>
- RMAG-2026-07-0034_RS_Mag-Revised — <https://arxiv.org/pdf/2609.08020#page=8>
- A Training-Free Mixture-of-Agents Framework for Multi-Document Summarization using LLMs and Knowledge Graphs — <https://arxiv.org/pdf/2606.03867#page=25>


