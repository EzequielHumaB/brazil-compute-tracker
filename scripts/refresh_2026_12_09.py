import json
CHECK = "2026-12-09"
R = json.load(open('compliance_reqs.json', encoding='utf-8'))
W = json.load(open('compliance_watch.json', encoding='utf-8'))

# ---- requirements: what changed in this check ----
upd = {
 "LAND-1": dict(
   legal_basis="Lei 5.709/1971, art. 1 §1; AGU Opinion LA-01/2010; STF ADPF 342 and ACO 2.463 (judged 23 Apr 2026)",
   detail="The Supreme Court ruled unanimously on 23 Apr 2026 that Brazilian companies with majority foreign capital count as foreign for rural land, so buying or leasing needs INCRA approval (Congress for large areas). Leases are covered too (Lei 8.629/1993, art. 23). The judgment was published on 21 Aug 2026. Motions asking the court to set when it takes effect are still pending, and unapproved deals risk being void.",
   change_note="Added the judgment and publication dates. The motions on when the ruling takes effect are still undecided."),
 "ENV-1": dict(
   legal_basis="Lei 15.190/2025 (General Licensing Law, in force since 4 Feb 2026); Lei 15.300/2025 (Special Environmental Licence); LC 140/2011; Lei 6.938/1981",
   detail="No federal rule makes an EIA/RIMA study automatic for data centers: the study required depends on size, location and impacts. Projects named strategic by decree can use the Special Environmental Licence (Lei 15.300/2025), capped at 12 months once studies are complete. In Caucaia (CE) federal prosecutors found a simplified report inadequate for a 210-300 MW project. The Supreme Court scheduled a virtual judgment of both laws (ADIs 7913, 7916, 7919 and ADC 102) for 27 Nov-4 Dec 2026; no outcome had been reported by 9 Dec.",
   change_note="The Supreme Court scheduled judgment of the licensing laws for 27 Nov-4 Dec 2026, outcome not yet reported. Added the Special Environmental Licence law (Lei 15.300/2025)."),
 "PWR-1": dict(
   detail="First-come queues are gone. The ONS runs two access seasons a year from 2027 and auctions capacity where demand exceeds it. The first round (6 Oct 2026) allocated 228 MW of the 451 MW requested, at bids averaging about US$154 per kW. The ONS confirmed the next season on 4 Dec 2026: registration 4-18 Jan 2027, admission by 2 Feb, competitive round 4-6 May. PDL 1.207/2025 seeks to suspend the decree, and PL 6218/2026 would write the policy into law.",
   source="ons.org.br; clickpetroleoegas.com.br; atlaspublico.com.br",
   change_note="The ONS published the 2027 season schedule on 4 Dec 2026. A new bill (PL 6218/2026) would make the policy law."),
 "PWR-2": dict(
   status="Proposed",
   detail="Requests filed with the ONS before 8 Dec 2025 are analysed under the old rules within 10 months. ANEEL's proposed transition rule covers load expansions by consumers already in the access process, limited to requests filed by 22 Jan 2026, and is not a general capacity reserve. Comments closed on 22 Nov 2026; the final decision is pending.",
   source="gov.br/aneel; cenarioenergia.com.br",
   change_note="The comment period closed on 22 Nov 2026. The rule would only cover requests filed by 22 Jan 2026."),
 "TAX-1": dict(
   detail="Requires federal tax regularity and no CADIN debt record; Simples companies are barred. Equipment suppliers can join as co-qualified entities. The decree that sets the procedure was still unpublished on 9 Dec 2026; the Ministry of Communications says it should come out by year end. Until it and the product lists are published, no company can use the regime.",
   source="ipnews.com.br; teletime.com.br",
   change_note="The decree has slipped from November. The government now says it will come by the end of December."),
 "TAX-2": dict(
   detail="Supply contracts or self-production must cover total demand. Which sources count is left to regulation. Reporting in late Nov 2026 says natural gas is likely to be accepted as low-emission. Investors are also asking to be exempted from the CDE energy-subsidy charge.",
   source="tvsimbrasil.com.br; bmalaw.com.br",
   change_note="Natural gas now looks likely to qualify. A request for a CDE charge exemption is also on the table."),
 "TAX-6": dict(
   detail="The regime runs five years, but relief on PIS/Cofins and IPI only lasts until 31 Dec 2026, when CBS and IBS start replacing them. The suspension only covers products on lists the regulation must publish, so if the decree slips past 31 Dec this part of the relief may never be usable. Only the Import Tax suspension continues, for goods with no domestic equivalent. No extension had been reported by 9 Dec.",
   source="tvsimbrasil.com.br; conjur.com.br",
   change_note="With the decree still out, the PIS/Cofins and IPI relief may expire before anyone can use it."),
}
for r in R:
    r["checked"] = CHECK
    r["changed"] = ""
    r["change_note"] = ""
    if r["id"] in upd:
        r.update(upd[r["id"]])
        r["changed"] = CHECK

# ---- watchlist ----
def w(date, item, why, status, source, change_note=""):
    return dict(date=date, item=item, why=why, status=status, source=source,
                checked=CHECK, changed=CHECK if change_note else "", change_note=change_note)

W = [
 w("2026-12", "Redata decree and ordinance",
   "Will set the qualification procedure, the product lists and which energy counts (natural gas likely in). The government's target is now the end of December.",
   "Expected", "ipnews.com.br; tvsimbrasil.com.br",
   "Missed the November target; the government now says by year end."),
 w("2026-12", "Redata PIS/Cofins and IPI relief expires (31 Dec)",
   "After this date only the Import Tax suspension remains. Without the decree, the relief may lapse unused.",
   "Scheduled", "conjur.com.br; tvsimbrasil.com.br",
   "At risk of expiring before the decree makes it usable."),
 w("2027-01", "PNAST: registration for the next access season (4-18 Jan)",
   "Projects that need transmission capacity must register in this window. Admission by 2 Feb; competitive round 4-6 May 2027.",
   "Scheduled", "ons.org.br",
   "Dates confirmed in the ONS schedule published 4 Dec 2026."),
 w("", "STF: challenges to the licensing laws (ADIs 7913, 7916, 7919; ADC 102)",
   "Cover the General Licensing Law and the Special Environmental Licence law. A virtual judgment was scheduled for 27 Nov-4 Dec 2026; no outcome reported by 9 Dec.",
   "Pending", "blog.amblegis.com.br",
   "Judgment was scheduled; result not yet reported. Now also covers Lei 15.300/2025."),
 w("", "STF: when the foreign rural land ruling takes effect",
   "The merits were decided on 23 Apr 2026. Motions ask the court to apply the ruling only going forward; if rejected, past deals without INCRA approval could be void.",
   "Pending", "conjur.com.br; sinoregmg.org.br"),
 w("", "ANEEL transition rule for queued large loads (CP 36/2026)",
   "Comments closed 22 Nov 2026. Would let consumers already in the queue, with requests filed by 22 Jan 2026, keep staged access.",
   "Proposed", "gov.br/aneel; cenarioenergia.com.br",
   "Comment period closed; awaiting ANEEL's decision."),
 w("", "PDL 1.207/2025 to suspend the PNAST decree",
   "Would undo the access-season model if passed. No vote reported.",
   "Bill", "legis.senado.leg.br"),
 w("", "PL 6218/2026 to write PNAST rules into law",
   "Would give the access-season model a statutory basis, answering claims that the decree overreached.",
   "Bill", "atlaspublico.com.br",
   "New bill found in this check."),
 w("", "Anatel decision on data center certification (Res. 780/2025, art. 6)",
   "The suspended article could return in a form aligned with Redata.",
   "Suspended", "teletime.com.br"),
 w("", "PL 1.680/2025: National Data Center Policy",
   "Priority grid access in areas with surplus generation, and defence and public-security data kept in Brazil. The rapporteur dropped the tax exemption. Awaiting a rapporteur in the Finance and Tax Committee, then the Justice Committee and the Senate.",
   "Bill", "camara.leg.br; telesintese.com.br",
   "Clarified that the tax exemption was dropped and a data-sovereignty clause added."),
 w("", "PL 2.338/2023: AI legal framework",
   "Still awaiting the rapporteur's report in the Chamber's special committee. The government wanted a vote by December; no date is set.",
   "Bill", "monitor.lcfconsulting.com.br"),
]
json.dump(R, open('compliance_reqs.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
json.dump(W, open('compliance_watch.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(R), sum(1 for r in R if r['changed']), len(W), sum(1 for x in W if x['changed']))
