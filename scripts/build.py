import json
R = []
def r(id, stage, requirement, authority, legal_basis, applies, status, risk, detail, source):
    R.append(dict(id=id, stage=stage, requirement=requirement, authority=authority, legal_basis=legal_basis,
                  applies=applies, status=status, risk=risk, detail=detail, source=source))

S1, S2, S3, S4, S5, S6, S7, S8 = ("1 · Site and land", "2 · Environmental licensing", "3 · Water", "4 · Power and grid",
    "5 · Construction and occupancy", "6 · Telecom", "7 · Tax and incentives", "8 · Data and operations")

r("LAND-1", S1, "Authorization to buy or lease rural land", "INCRA; National Congress above 100 MEI",
  "Lei 5.709/1971, art. 1 §1; AGU Opinion LA-01/2010; STF ADPF 342 and ACO 2.463 (2026)", "foreign+rural", "In force", "High",
  "The Supreme Court ruled in 2026 that Brazilian companies with majority foreign capital count as foreign for rural land, so buying or leasing needs INCRA approval (Congress for large areas). Leases are covered too (Lei 8.629/1993, art. 23). When the ruling takes effect is still undecided, and unapproved deals risk being void.",
  "sinoregmg.org.br; weberadvogados.com")
r("LAND-2", S1, "Zoning and land-use compatibility", "Municipality",
  "Federal Constitution, arts. 30 and 182; municipal master plan (plano diretor)", "all", "In force", "Medium",
  "The city decides whether a data center may operate on the site. The environmental licence no longer waits for the municipal land-use certificate (Lei 15.190/2025), but the project must still comply with zoning.",
  "conjur.com.br")
r("LAND-3", S1, "Real estate due diligence and lease registration", "Real estate registry (cartório)",
  "Lei 8.245/1991 (Tenancy Law)", "all", "In force", "Low",
  "Check liens, ownership and prior construction approvals. Register the lease so it survives a sale of the property and secures a right of first refusal.",
  "cesconbarrieu.com.br")

r("ENV-1", S2, "Environmental licence for the site", "State environmental agency (single licensing body)",
  "Lei 15.190/2025 (General Licensing Law, in force since 4 Feb 2026); LC 140/2011; Lei 6.938/1981", "all", "In force", "High",
  "No federal rule makes an EIA/RIMA study automatic for data centers: the study required depends on size, location and impacts. Large campuses face pressure to do one. In Caucaia (CE) federal prosecutors found a simplified report inadequate for a 210-300 MW project. Three challenges to the 2025 law (ADIs 7913, 7916, 7919) are pending at the Supreme Court.",
  "conjur.com.br; agenciabrasil.ebc.com.br")
r("ENV-2", S2, "Consultation with Indigenous and traditional communities", "FUNAI; licensing agency",
  "ILO Convention 169 (Decreto 10.088/2019)", "all", "In force", "High",
  "Applies when the site affects Indigenous or traditional territory. The Caucaia licence was issued without consulting the neighbouring Anacé people, and FUNAI asked for it to be suspended.",
  "conjur.com.br")

r("WAT-1", S3, "Water use grant (outorga)", "State water agency, or ANA for federal rivers",
  "Lei 9.433/1997, art. 12", "water", "In force", "High",
  "Needed to draw water from a river or well. Insignificant uses are exempt, but each basin sets its own threshold and the use usually still has to be registered. The Caucaia licence was issued without a water grant, which prosecutors flagged.",
  "conjur.com.br; modeloinicial.com.br")

r("PWR-1", S4, "Transmission grid access through PNAST access seasons", "ONS (grid operator), ANEEL, MME",
  "Decreto 12.772/2025 (PNAST); MME Normative Ordinance 129/2026", "transmission", "In force", "High",
  "First-come queues are gone. The ONS runs two access seasons a year from 2027 and auctions capacity where demand exceeds it. The first round (6 Oct 2026) allocated 228 MW of the 451 MW requested, at bids averaging about US$154 per kW. A bill in Congress (PDL 1.207/2025) seeks to suspend the decree.",
  "clickpetroleoegas.com.br; cesconbarrieu.com.br")
r("PWR-2", S4, "Transition rules for projects already in the queue", "ANEEL",
  "ANEEL Public Consultation 36/2026 (proposal)", "transmission", "Proposed", "Medium",
  "Requests filed with the ONS before 8 Dec 2025 are analysed under the old rules within 10 months. ANEEL has proposed a wider transition for large loads, including data centers, through 2029.",
  "cesconbarrieu.com.br; energialimpa.live")
r("PWR-3", S4, "Distribution grid connection and guarantees", "Local distribution company; ANEEL",
  "ANEEL Normative Resolution 1.000/2021; ANEEL Polaris decision (3 Mar 2026)", "distribution", "In force", "Medium",
  "PNAST does not cover distribution connections. ANEEL treats financial guarantees for distribution access as exceptional and decides case by case.",
  "cesconbarrieu.com.br")
r("PWR-4", S4, "Energy procurement", "CCEE (free market); generators",
  "Free energy market (ACL) rules", "all", "In force", "Low",
  "Large consumers can buy power directly through long-term contracts (PPAs) or self-produce, which can exempt some sector charges.",
  "cesconbarrieu.com.br")

r("BLD-1", S5, "Building permit", "Municipality",
  "Municipal building code", "all", "In force", "Medium",
  "A registered engineer or architect submits the construction plans for approval before works begin.",
  "cesconbarrieu.com.br")
r("BLD-2", S5, "Fire Department certificate (AVCB)", "State Fire Department",
  "Lei 13.425/2017; state fire safety codes", "all", "In force", "Medium",
  "Needed before operating. Covers fire suppression and detection, which is a major cost line for data halls.",
  "cesconbarrieu.com.br")
r("BLD-3", S5, "Operating licence (LIF / alvará de funcionamento)", "Municipality",
  "Municipal law", "all", "In force", "Medium",
  "Confirms the building is fit for its use under zoning rules once the project is ready to operate.",
  "cesconbarrieu.com.br")

r("TEL-1", S6, "Anatel conformity assessment for telecom-integrated data centers", "Anatel",
  "Anatel Resolution 780/2025, art. 6", "connectivity", "Suspended", "Medium",
  "Would require certification before operating, and within three years for existing sites. Anatel's board suspended the article in early 2026 while it aligns the rule with Redata, and declared telecom-linked data centers critical infrastructure.",
  "teletime.com.br; cesconbarrieu.com.br")
r("TEL-2", S6, "Multimedia communication licence (SCM) to sell connectivity", "Anatel",
  "Anatel regulation (SCM)", "connectivity", "In force", "Medium",
  "Needed when the operator links clients' premises to their nearest point of presence, which is a telecom service to third parties.",
  "cesconbarrieu.com.br")
r("TEL-3", S6, "Private limited service licence (SLP) for an own network", "Anatel",
  "Anatel regulation (SLP)", "all", "In force", "Low",
  "May be needed when the operator runs its own network to interconnect its facilities.",
  "cesconbarrieu.com.br")
r("TEL-4", S6, "Certification (homologação) of telecom equipment", "Anatel",
  "Anatel Resolution 715/2019", "all", "In force", "Medium",
  "Telecom equipment needs Anatel approval before use in Brazil, which affects import timelines.",
  "cesconbarrieu.com.br")

r("TAX-1", S7, "Redata qualification (habilitação)", "Receita Federal (Ministry of Finance)",
  "Lei 11.196/2005, art. 11-A, inserted by Lei 15.504/2026", "redata", "Pending regulation", "High",
  "Requires federal tax regularity and no CADIN debt record; Simples companies are barred. Equipment suppliers can join as co-qualified entities. The decree and ordinance that set the procedure have not been confirmed as published.",
  "carraglobe.com; neofeed.com.br")
r("TAX-2", S7, "Redata: all electricity from renewable or low-emission sources", "MME and Ministry of Finance (regulation)",
  "Lei 11.196/2005, art. 11-B, III", "redata", "Pending regulation", "High",
  "Supply contracts or self-production must cover total demand. Which sources count is left to regulation: the MME wants natural gas included, Finance wants offsets.",
  "bmalaw.com.br")
r("TAX-3", S7, "Redata: water usage effectiveness of 0.05 L/kWh or less", "Receita Federal; regulation",
  "Lei 11.196/2005, art. 11-B", "redata", "In force", "High",
  "Measured annually and published in a sustainability report with the energy sources used. Missing it means repaying the suspended taxes with interest and penalties.",
  "senado.leg.br; carraglobe.com")
r("TAX-4", S7, "Redata: offer at least 10% of capacity to the domestic market", "Receita Federal",
  "Lei 11.196/2005, art. 11-B, I", "redata", "In force", "Medium",
  "8% in the North, Northeast and Centre-West. Can be replaced by an extra 10% R&D investment. A breach suspends benefits and cancels the qualification after 180 days, with a two-year ban.",
  "senado.leg.br; carraglobe.com")
r("TAX-5", S7, "Redata: invest 2% of equipment value in Brazilian R&D", "Receita Federal",
  "Lei 11.196/2005, art. 11-B, V", "redata", "In force", "Medium",
  "1.6% in the North, Northeast and Centre-West. Projects run with research institutions, universities or qualified organizations.",
  "senado.leg.br; cesconbarrieu.com.br")
r("TAX-6", S7, "Redata PIS/Cofins and IPI relief ends 31 Dec 2026", "Receita Federal",
  "Lei 11.196/2005, art. 11-J; tax reform (CBS/IBS)", "redata", "In force", "High",
  "The regime runs five years, but relief on PIS/Cofins and IPI only lasts until 31 Dec 2026, when CBS and IBS start replacing them. Only the Import Tax suspension continues, and only for goods with no domestic equivalent.",
  "conjur.com.br; grm.com.br")
r("TAX-7", S7, "Municipal services tax (ISS) on data center services", "Municipality",
  "LC 116/2003", "all", "In force", "Low",
  "Data processing pays 2% to 5% depending on the city. Pure space rental with no service generally pays none. Contracts need case-by-case review.",
  "cesconbarrieu.com.br")
r("TAX-8", S7, "Tax reform transition to CBS and IBS", "Receita Federal; IBS Committee",
  "LC 214/2025", "all", "In force", "Medium",
  "CBS and IBS replace PIS/Cofins, ISS and ICMS gradually from 2026. Exports of data center services stay exempt.",
  "cesconbarrieu.com.br")
r("FIN-1", S7, "Incentivized infrastructure debentures", "Ministry of Communications",
  "Lei 12.431/2011", "connectivity", "In force", "Low",
  "Data centers that directly support telecom networks can qualify as priority projects, letting investors earn tax-advantaged returns. The eligibility ordinance is still being prepared.",
  "cesconbarrieu.com.br")

r("DAT-1", S8, "LGPD data protection compliance", "ANPD",
  "Lei 13.709/2018 (LGPD)", "all", "In force", "Medium",
  "A colocation provider that only supplies space, power and cooling is not automatically a controller or processor. Fines reach 2% of Brazilian revenue, capped at about US$9.6M (R$50M) per infraction.",
  "conjur.com.br; cesconbarrieu.com.br")
r("DAT-2", S8, "International transfers of personal data", "ANPD",
  "ANPD Resolution 19/2024; ANPD Resolution 32/2026 (EU adequacy)", "all", "In force", "Medium",
  "Transfers abroad need standard contractual clauses or another approved mechanism. Since 2026 the EU is recognized as adequate. Brazil has no general data localization requirement.",
  "confidata.com.br; conjur.com.br")
r("DAT-3", S8, "Cloud rules that bank clients pass down", "Central Bank (BCB)",
  "CMN Resolution 4.893/2021", "all", "In force", "Low",
  "Financial institutions must meet cloud-contracting rules, including notice for storage abroad, which flow into their contracts with data center and cloud providers.",
  "bcb.gov.br")

W = [
 dict(date="2026-12", item="Redata PIS/Cofins and IPI relief expires", why="Equipment bought after this date only keeps the Import Tax suspension, unless new rules extend relief under CBS and IBS.", status="Scheduled", source="conjur.com.br"),
 dict(date="2027-01", item="PNAST: registration for the next access season (4-18 Jan)", why="Projects that need transmission capacity must register now. The competitive round follows on 4-6 May 2027.", status="Scheduled", source="clickpetroleoegas.com.br"),
 dict(date="", item="Redata decree and ordinance", why="Will set the qualification procedure, eligible energy sources (natural gas is disputed) and how water efficiency is measured.", status="Pending", source="neofeed.com.br; bmalaw.com.br"),
 dict(date="", item="STF: when the foreign rural land ruling takes effect", why="Motions ask the court to apply it only going forward. If rejected, past deals without INCRA approval could be void.", status="Pending", source="sinoregmg.org.br"),
 dict(date="", item="STF: challenges to the General Licensing Law (ADIs 7913, 7916, 7919)", why="Could strike down simplified licence routes now used by some projects.", status="Pending", source="agenciabrasil.ebc.com.br"),
 dict(date="", item="Congress: vetoes on the Special Environmental Licence (LAE)", why="Seven vetoes on fast-track licensing for strategic projects are still to be voted.", status="Pending", source="senado.leg.br"),
 dict(date="", item="ANEEL transition rule for queued large loads (CP 36/2026)", why="Decides whether data centers already in the queue keep their place.", status="Proposed", source="energialimpa.live"),
 dict(date="", item="PDL 1.207/2025 to suspend the PNAST decree", why="Would undo the access-season model if passed.", status="Bill", source="cesconbarrieu.com.br"),
 dict(date="", item="Anatel decision on data center certification (Res. 780/2025, art. 6)", why="The suspended article could return in a form aligned with Redata.", status="Suspended", source="teletime.com.br"),
 dict(date="", item="PL 1.680/2025: National Data Center Policy", why="Would give data centers priority grid access in areas with surplus generation and create special processing zones. Passed the Chamber's science committee in June 2026; still needs two committees and the Senate.", status="Bill", source="tiinside.com.br; telesintese.com.br"),
 dict(date="", item="PL 2.338/2023: AI legal framework", why="Passed the Senate in 2024. The Chamber's rapporteur put the vote after the October 2026 elections.", status="Bill", source="monitor.lcfconsulting.com.br"),
]
json.dump(R, open('compliance_reqs.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(W, open('compliance_watch.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(R), len(W), len(set(x['id'] for x in R)))
