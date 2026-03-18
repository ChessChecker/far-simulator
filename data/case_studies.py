# ------------------------------------------------------------------
# case_studies.py
# Purpose: Structured case study data for FAR/CAS Interview Simulator
# Source: FAR | DFARS | CAS Compliance Mastery Guide
# 25 case studies across 6 domains
# ------------------------------------------------------------------

DOMAINS = [
    'Cost Allowability',
    'Indirect Rates and CAS',
    'Billing and Contract Types',
    'DCAA Audit',
    'Forward Pricing',
    'Ethics and Compliance'
]

CASE_STUDIES = [

    # ==============================================================
    # DOMAIN 1: COST ALLOWABILITY
    # ==============================================================
    {
        'id':           1,
        'domain':       'Cost Allowability',
        'title':        'The Reasonable, Allocable, Allowable Trinity',
        'far_citations':['FAR 31.201-2', 'FAR 31.201-4',
                         'FAR 31.205-14'],
        'scenario': '''
Your VP of Business Development wants to charge a $50,000 executive
retreat at a resort — with golf, spa access, and a team dinner — to
your largest cost-plus contract as a "strategic planning session."
The PM argues it is business development and should be allowable.

What do you do as Director of Finance?
        '''.strip(),
        'key_points': [
            'Apply all three tests independently — reasonable, '
            'allocable, AND allowable under FAR 31.205',
            'FAR 31.205-14 makes entertainment expressly unallowable '
            'regardless of business purpose or label',
            'The dominant nature of the cost determines its character '
            '— a resort with golf and spa is entertainment',
            'Sequester immediately — do not allow it to flow into '
            'any indirect pool or direct charge',
            'Document determination in writing — oral decisions '
            'create liability at audit',
            'Reverse and recode to unallowable GL account if already '
            'coded to contract',
            'Escalate to legal/compliance if leadership pushes back'
        ],
        'far_framework': '''
FAR 31.205-14 makes entertainment costs expressly unallowable
regardless of business purpose. The label "strategic planning"
does not change the character of the cost. Apply the dominant
nature test — a resort retreat with golf and spa is entertainment.
Sequester to unallowable account, document in writing, do not bill.
        '''.strip(),
        'difficulty':   'Medium',
        'interview_q':  'Walk me through how you determine whether '
                       'a cost is allowable under a cost-plus '
                       'government contract.'
    },

    {
        'id':           2,
        'domain':       'Cost Allowability',
        'title':        'Unallowable Cost Sequestration',
        'far_citations':['FAR 31.201-6', 'FAR 42.709',
                         'CAS 405', 'FAR 31.205-22',
                         'FAR 31.205-47'],
        'scenario': '''
During month-end review you discover $180,000 in legal fees coded
to your G&A pool — a mix of contract dispute legal fees (allowable),
lobbying legal fees (FAR 31.205-22), and fees for defending a senior
executive in a personal securities matter (FAR 31.205-47).
Your billing is due in 72 hours.

What do you do?
        '''.strip(),
        'key_points': [
            'Do not bill until the pool is clean — 72-hour deadline '
            'does not justify billing unallowable costs',
            'Separate the three categories immediately by legal matter',
            'Contract dispute fees — allowable under FAR 31.205-33 '
            'if documented',
            'Lobbying fees — expressly unallowable under FAR 31.205-22',
            'Personal legal defense — unallowable under FAR 31.205-47',
            'Recode unallowable amounts to designated unallowable '
            'GL accounts — actual recode, not just a memo entry',
            'Recalculate corrected G&A rate with cleaned pool',
            'Notify ACO if prior billings included these costs — '
            'obligation to correct overpayments',
            'False Claims Act exposure if knowingly billed'
        ],
        'far_framework': '''
Do not bill. Decompose by matter. Contract dispute fees stay in
pool per FAR 31.205-33. Lobbying fees recode to unallowable per
FAR 31.205-22. Personal defense recode per FAR 31.205-47.
Recalculate rate. Check prior billings. Document everything.
FAR 31.201-6 and CAS 405 require system-level segregation.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'How do you ensure unallowable costs do not '
                       'make it into your indirect rate pools?'
    },

    {
        'id':           3,
        'domain':       'Cost Allowability',
        'title':        'Executive Compensation Cap',
        'far_citations':['FAR 31.205-6(p)', '10 U.S.C. 3744',
                         'NDAA Annual Adjustment'],
        'scenario': '''
Your company has five executives with total compensation ranging
from $600,000 to $2,400,000. The current year NDAA cap is $575,000.
Your CFO asks you to set up the indirect cost structure and determine
how much executive compensation is recoverable on government contracts.

Walk through your analysis.
        '''.strip(),
        'key_points': [
            'Cap applies per person per year — not to aggregate pool',
            'Recoverable amount is the lesser of actual comp or cap',
            'Excess above cap must be sequestered to unallowable account',
            'Only capped portion flows into indirect pool',
            'Set up per-executive monthly tracking schedule',
            'Cap applies to top five most highly compensated executives',
            'Total comp includes salary, bonus, deferred comp, benefits',
            'Update cap annually when NDAA is passed',
            'Reasonableness test applies independently of cap'
        ],
        'far_framework': '''
FAR 31.205-6(p): cap applies per person per year. Calculate
allowable as MIN(actual, cap) for each executive individually.
Sequester excess to unallowable account. Monitor monthly.
Update cap each year from NDAA. Apply to top five executives.
        '''.strip(),
        'difficulty':   'Medium',
        'interview_q':  'How have you handled executive compensation '
                       'in your indirect cost pools?'
    },

    {
        'id':           4,
        'domain':       'Cost Allowability',
        'title':        'IR&D and B&P Ceiling Management',
        'far_citations':['FAR 31.205-18', 'DFARS 231.205-18',
                         'CAS 420'],
        'scenario': '''
Your IR&D pool has $4,200,000 in costs against a negotiated ceiling
of $3,500,000. Your B&P pool has $1,800,000 against a ceiling of
$2,100,000. You are preparing your final rate submission.

How do you handle the IR&D overrun and what do you tell leadership?
        '''.strip(),
        'key_points': [
            '$700K IR&D excess above ceiling is unallowable',
            'B&P is within ceiling — fully allowable',
            'Unallowable IR&D cannot be shifted to B&P pool',
            'Disclose ceiling and actual vs allowed split in submission',
            'IR&D and B&P must be in separate pools',
            'DFARS 231.205-18 requires DoD relevance documentation',
            'Use overrun data to negotiate higher ceiling next year',
            'Monitor monthly — do not discover overrun at year-end',
            'Document each IR&D project with DoD nexus'
        ],
        'far_framework': '''
Remove $700K from IR&D pool to unallowable account per FAR 31.205-18.
B&P clean — full $1.8M allowable. Cannot offset between pools.
Disclose in rate submission. Document DoD relevance per DFARS.
Negotiate higher ceiling next year with project-level data.
        '''.strip(),
        'difficulty':   'Medium',
        'interview_q':  'Walk me through how you manage IR&D and B&P '
                       'in your indirect cost structure.'
    },

    {
        'id':           5,
        'domain':       'Cost Allowability',
        'title':        'Marketing Cost Allowability Analysis',
        'far_citations':['FAR 31.205-1', 'FAR 31.205-38',
                         'FAR 31.205-14'],
        'scenario': '''
Your marketing department submits $220,000 in costs:
- $45,000 trade show booth
- $30,000 technical paper presentation at same show
- $80,000 brand awareness ad campaign in defense trade magazine
- $40,000 capabilities brochure sent to contracting officers
- $25,000 client appreciation dinner

Classify each cost and calculate net allowable.
        '''.strip(),
        'key_points': [
            'Trade show booth — unallowable advertising '
            'per FAR 31.205-1(f)(1)',
            'Technical paper — allowable public relations '
            'per FAR 31.205-1(d)',
            'Brand awareness campaign — unallowable image '
            'advertising per FAR 31.205-1',
            'Capabilities brochure to COs — allowable selling '
            'costs per FAR 31.205-38',
            'Client dinner — unallowable entertainment '
            'per FAR 31.205-14',
            'Net allowable: $70,000 ($30K paper + $40K brochure)',
            'Sequester $150,000',
            'Same event can have both allowable and unallowable '
            'costs — code separately',
            'Character of cost determines allowability, not venue'
        ],
        'far_framework': '''
Booth: unallowable FAR 31.205-1(f)(1). Paper: allowable FAR
31.205-1(d). Brand ad: unallowable FAR 31.205-1. Brochure:
allowable FAR 31.205-38. Dinner: unallowable FAR 31.205-14.
Net allowable $70,000. Sequester $150,000.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'How do you distinguish allowable marketing '
                       'costs from unallowable advertising under FAR?'
    },

    # ==============================================================
    # DOMAIN 2: INDIRECT RATES AND CAS
    # ==============================================================
    {
        'id':           6,
        'domain':       'Indirect Rates and CAS',
        'title':        'Compliant Indirect Rate Structure Design',
        'far_citations':['CAS 418', 'FAR 31.203', 'FAR 42.1701'],
        'scenario': '''
Your company acquires a software subsidiary with 200 engineers.
Your existing structure has one fringe pool, one overhead pool
(allocated on direct labor dollars), and one G&A pool. The acquired
company has mostly direct labor with minimal facilities costs, while
your legacy business has significant equipment and facilities costs.
The CFO wants to integrate all costs into existing pools immediately.

What is your analysis and recommendation?
        '''.strip(),
        'key_points': [
            'Immediate integration likely violates CAS 418',
            'CAS 418 requires costs in a pool have similar '
            'causal/beneficial relationship to allocation base',
            'Legacy overhead includes facilities costs driven by '
            'square footage — wrong base for software engineers',
            'Consider separate overhead pools for each segment',
            'Software segment may need labor-only overhead pool',
            'CAS 418 disclosure statement must be updated',
            'ACO notification required for accounting changes',
            'Equitable adjustment may be required on existing contracts',
            'Analyze allocation base options before integrating'
        ],
        'far_framework': '''
CAS 418: costs in pool must have similar causal/beneficial
relationship to base. Legacy facilities overhead on software
engineers distorts allocation. Recommend separate pools.
Update disclosure statement. Notify ACO before changes.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'How do you structure indirect cost pools '
                       'when your business has materially different '
                       'cost profiles across segments?'
    },

    {
        'id':           7,
        'domain':       'Indirect Rates and CAS',
        'title':        'G&A Base Selection — TCI vs Value-Added',
        'far_citations':['CAS 410', 'FAR 31.203'],
        'scenario': '''
Your company has $1,445,000 in direct labor, $2,030,000 in direct
subcontracts on one large DARPA contract, and $1,301,000 in G&A
pool costs. Your CFO asks whether to use TCI or value-added as
the G&A allocation base and what the financial impact is.

Walk through your analysis and recommendation.
        '''.strip(),
        'key_points': [
            'CAS 410 governs G&A base selection',
            'TCI includes all costs including subcontracts',
            'Value-added excludes direct materials and subcontracts',
            'TCI rate: $1,301,000 / $4,626,000 = 28.1%',
            'Value-added rate: $1,301,000 / $2,596,000 = 50.1%',
            'Subcontracts of $2,030,000 exceed direct labor of '
            '$1,445,000 — distortion exists',
            'Subcontractors manage their own G&A — charging our '
            'rate on their costs is not rational',
            'Value-added appropriate when SubK is large relative '
            'to labor',
            'Document ratio analysis to defend choice to ACO'
        ],
        'far_framework': '''
CAS 410: value-added appropriate when subcontracts are large
relative to labor. $2.03M SubK vs $1.45M DL = 1.4:1 ratio.
Value-added eliminates distortion. TCI rate 28.1%, VA rate 50.1%.
Recommend value-added — document SubK ratio for ACO defense.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'Which G&A allocation base do you use and '
                       'how did you determine it was appropriate '
                       'under CAS 410?'
    },

    {
        'id':           8,
        'domain':       'Indirect Rates and CAS',
        'title':        'Service Center Sequential Closing',
        'far_citations':['CAS 418', 'FAR 31.203'],
        'scenario': '''
Your company has two service centers — IT (allocates on user count)
and Facilities (allocates on square footage). IT provides services
to Facilities, Overhead, and G&A. Facilities provides services to
Overhead and G&A only. Your CFO asks you to explain how service
center costs flow into the indirect rate structure.

Walk through the sequential closing process.
        '''.strip(),
        'key_points': [
            'CAS 418 requires sequential closing for service centers',
            'Close in descending order of services provided to '
            'other service centers',
            'IT closes first — it serves Facilities and other pools',
            'Facilities closes second — IT already closed',
            'After IT closes, Facilities pool includes IT allocation',
            'After Facilities closes, OH and G&A include both SC costs',
            'Prevents circular allocation between IT and Facilities',
            'Allocation base must reflect actual consumption',
            'IT: user count, Facilities: square footage per CAS 418'
        ],
        'far_framework': '''
CAS 418: sequential closing prevents circular allocations. Close
IT first (serves most other SCs). IT allocates to Facilities, OH,
G&A on user count. Then Facilities (loaded with IT costs) allocates
to OH and G&A on square footage. Final pools contain all SC costs.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'Walk me through how you apply sequential '
                       'closing to service centers in your indirect '
                       'rate structure.'
    },

    # ==============================================================
    # DOMAIN 3: BILLING AND CONTRACT TYPES
    # ==============================================================
    {
        'id':           9,
        'domain':       'Billing and Contract Types',
        'title':        'Contract Type Risk and Cost Accounting',
        'far_citations':['FAR Part 16', 'FAR 52.215-2'],
        'scenario': '''
Your portfolio has four contracts: a $5M CPFF Army contract,
a $3.2M CPFF Air Force contract, a $1.8M T&M Navy contract,
and a $950,000 FFP GSA contract. Your controller asks which
contracts require the most rigorous cost accounting and why.

Explain your analysis by contract type.
        '''.strip(),
        'key_points': [
            'CPFF requires most rigorous — every allowable cost '
            'gets billed, every indirect rate decision affects billing',
            'FFP requires least — price fixed at award, government '
            'does not care about actual costs',
            'T&M — fixed labor rates, materials at cost, '
            'labor hour verification required',
            'DCAA has full audit rights on CPFF per FAR 52.215-2',
            'DCAA has limited rights on FFP — price already fixed',
            'Indirect rate errors on CPFF affect all cost billings',
            'T&M requires verification hours actually worked',
            'Contract type determines FCA exposure level'
        ],
        'far_framework': '''
CPFF: highest risk, full DCAA audit rights per FAR 52.215-2.
Every indirect rate decision affects billing. FFP: lowest risk,
fixed price regardless of actual costs, limited audit rights.
T&M: medium risk, fixed rates plus materials at cost.
        '''.strip(),
        'difficulty':   'Medium',
        'interview_q':  'Which contract type requires the most '
                       'rigorous cost accounting controls and why?'
    },

    {
        'id':           10,
        'domain':       'Billing and Contract Types',
        'title':        'Provisional Rate Billing and True-Up',
        'far_citations':['FAR 42.703-1', 'FAR 52.216-7',
                         'FAR 42.703-2'],
        'scenario': '''
Your provisional fringe rate is 42% but your actual fringe rate
at year-end is 45.88%. You have been billing all year using the
42% provisional rate on CPFF contracts. Your total direct labor
billed was $1,445,000.

What is the financial impact and what do you do?
        '''.strip(),
        'key_points': [
            'Underbilling situation — actual rate higher than provisional',
            'Calculate the underbilling: $1,445,000 x (45.88% - 42%) '
            '= $56,026',
            'Submit final rate proposal showing actual rates',
            'Recover underbilling through final rate settlement',
            'FAR 52.216-7 governs allowable cost and payment clause',
            'Final rates negotiated with ACO after year-end',
            'Overpayment situation is more serious — must notify ACO',
            'Provisional rates are estimates — true-up at year-end '
            'is normal process',
            'Update provisional rates if significant deviation mid-year'
        ],
        'far_framework': '''
FAR 52.216-7: provisional rates used during year, final rates
settled after year-end. Calculate underbilling on $1.445M labor.
Submit incurred cost proposal. Negotiate final rates with ACO.
Recover underbilling in final settlement. Update provisionals
if deviation is material mid-year.
        '''.strip(),
        'difficulty':   'Medium',
        'interview_q':  'How do provisional rates work and what '
                       'happens when actual rates differ '
                       'significantly from provisionals?'
    },

    # ==============================================================
    # DOMAIN 4: DCAA AUDIT
    # ==============================================================
    {
        'id':           11,
        'domain':       'DCAA Audit',
        'title':        'Floor Check Response',
        'far_citations':['FAR 52.215-2', 'DCAA CAM 5-1100'],
        'scenario': '''
DCAA auditors arrive unannounced at 9am and announce they are
conducting a floor check on your largest CPFF contract. They want
to interview three engineers charging to the contract and review
their timesheets for the past two weeks.

How do you respond and what do you do to facilitate the audit?
        '''.strip(),
        'key_points': [
            'FAR 52.215-2 grants DCAA unannounced floor check rights',
            'You must cooperate — do not obstruct or delay',
            'Notify your legal/compliance team immediately',
            'Accompany auditors — do not leave them unsupervised',
            'Notify the three engineers being interviewed',
            'Pull timesheet records immediately',
            'Engineers should explain their charge codes accurately',
            'Do not coach employees on what to say',
            'Document everything that occurs during the visit',
            'Follow up in writing on any findings or requests'
        ],
        'far_framework': '''
FAR 52.215-2: DCAA has right of access without prior notice.
Cooperate fully. Notify legal. Accompany auditors. Pull records.
Do not obstruct. Do not coach employees. Document the visit.
Respond in writing to any findings within required timeframe.
        '''.strip(),
        'difficulty':   'Medium',
        'interview_q':  'DCAA shows up unannounced for a floor check. '
                       'Walk me through exactly what you do.'
    },

    {
        'id':           12,
        'domain':       'DCAA Audit',
        'title':        'Incurred Cost Submission Preparation',
        'far_citations':['FAR 52.215-2', 'FAR 42.703-2',
                         'FAR 52.216-7'],
        'scenario': '''
Your fiscal year ended September 30. You must prepare and submit
your incurred cost submission (ICS) to DCAA. You have five CPFF
contracts. Your indirect rates changed significantly from
provisional to actual. What must the submission include and
what are the key compliance risks?

        '''.strip(),
        'key_points': [
            'ICS due within 6 months of fiscal year end',
            'Must include schedule of direct costs by contract',
            'Must include indirect cost pool schedules',
            'Must identify and exclude all unallowable costs',
            'Must reconcile to financial statements',
            'Rate variances between provisional and actual '
            'create under/overbilling situations',
            'Overbillings must be identified and repaid',
            'DCAA will audit pool compositions and allocation bases',
            'CAS 401 consistency between estimating and actual required',
            'Statute of limitations is 6 years — DCAA can audit '
            'submissions for 6 years after submission'
        ],
        'far_framework': '''
FAR 42.703-2: ICS due 6 months after FYE. Include all schedules,
pool compositions, direct cost by contract, unallowable exclusions.
Reconcile to financials. Identify rate variances. Repay overbillings.
DCAA has 6-year audit window. Accuracy is critical.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'Walk me through preparing an incurred cost '
                       'submission — what must it include and what '
                       'are the key risks?'
    },

    # ==============================================================
    # DOMAIN 5: FORWARD PRICING
    # ==============================================================
    {
        'id':           13,
        'domain':       'Forward Pricing',
        'title':        'Forward Pricing Rate Proposal',
        'far_citations':['FAR 15.407-3', 'FAR 42.1701',
                         'CAS 401'],
        'scenario': '''
You are preparing a forward pricing rate proposal for next year.
Your historical fringe rate is 45.88%, overhead is 23.15%, and
G&A on value-added is 50.12%. You expect fringe to increase to
48% due to healthcare cost increases and overhead to decrease to
21% due to a major equipment fully depreciating. G&A is stable.

How do you build and support your forward pricing rates?
        '''.strip(),
        'key_points': [
            'Forward pricing rates used in proposals for future work',
            'Must be consistent with actual rate accumulation '
            'per CAS 401',
            'Document support for each rate change',
            'Fringe increase: healthcare premium increase '
            'documentation required',
            'Overhead decrease: depreciation schedule showing '
            'equipment fully depreciated',
            'DCAA will compare proposed rates to historical actuals',
            'Significant deviations require explanation',
            'FPRA negotiated with ACO — binding once agreed',
            'Must update FPRA if rates change materially mid-year',
            'Trend analysis from 3 prior years strengthens proposal'
        ],
        'far_framework': '''
FAR 15.407-3: forward pricing rates used in proposals must be
supportable and consistent with actual practices per CAS 401.
Document each change with specific driver. DCAA compares to
3-year actuals. Negotiate FPRA with ACO. Update if rates change.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'How do you build a forward pricing rate '
                       'proposal and defend it to DCAA?'
    },

    {
        'id':           14,
        'domain':       'Forward Pricing',
        'title':        'Defective Pricing',
        'far_citations':['FAR 15.408', 'FAR 52.215-10',
                         'TINA — 10 U.S.C. 3702'],
        'scenario': '''
Your company submitted a certified cost or pricing data package
for a $12M sole source contract. After award, DCAA discovers that
at the time of certification you had a vendor quote that was 15%
lower than the price used in your proposal, and you did not
disclose it. DCAA is alleging defective pricing.

What is your exposure and how do you respond?
        '''.strip(),
        'key_points': [
            'TINA requires disclosure of all cost or pricing data '
            'that is accurate, complete, and current at time of '
            'agreement',
            'Defective pricing = data not disclosed that would have '
            'reduced the negotiated price',
            'Government can recover price reduction plus interest '
            'plus penalty',
            'Penalty up to the amount of overpayment',
            'Conduct immediate internal review of what was known '
            'and when',
            'Engage outside counsel — this is a significant '
            'legal matter',
            'Voluntary disclosure may reduce penalty exposure',
            'DCAA has burden of proving causation — must show '
            'undisclosed data would have affected price',
            'Statute of limitations considerations'
        ],
        'far_framework': '''
TINA requires all cost/pricing data be accurate, complete, current
at certification. Undisclosed vendor quote = defective pricing.
Exposure: price reduction plus interest plus penalty up to
overpayment amount. Engage counsel. Internal review. Consider
voluntary disclosure to reduce penalty.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'What is defective pricing and what is '
                       'your exposure if DCAA alleges it?'
    },

    # ==============================================================
    # DOMAIN 6: ETHICS AND COMPLIANCE
    # ==============================================================
    {
        'id':           15,
        'domain':       'Ethics and Compliance',
        'title':        'False Claims Act — Knowing Submission',
        'far_citations':['31 U.S.C. 3729', 'FAR 52.203-13',
                         'FAR 3.1003'],
        'scenario': '''
Your billing manager informs you that for the past six months,
entertainment costs totaling $85,000 have been included in your
G&A pool and billed to CPFF contracts. She says the prior Director
knew but decided not to correct it because "DCAA never questions
entertainment costs that small." You are the new Director.

What do you do?
        '''.strip(),
        'key_points': [
            'This is a knowing False Claims Act violation',
            'FCA: treble damages plus $27,000 per false claim',
            'Six months of billings = multiple false claims',
            'Prior knowledge makes this intentional — highest '
            'FCA exposure',
            'You must not continue the violation',
            'Engage outside counsel immediately',
            'Consider voluntary disclosure — DOJ False Claims '
            'Act voluntary disclosure program',
            'Calculate total overbilling and interest',
            'Notify ACO and prepare to repay',
            'Implement corrective controls immediately',
            'Document your actions from day one as new Director'
        ],
        'far_framework': '''
31 U.S.C. 3729: knowing submission of false claim. Six months
= multiple claims. Treble damages plus per-claim penalties.
Engage counsel. Voluntary disclosure. Calculate overbilling.
Notify ACO. Repay. Implement controls. Document your remediation
actions from day one.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'You discover your predecessor knowingly '
                       'billed unallowable costs. What do you do?'
    },

    {
        'id':           16,
        'domain':       'Ethics and Compliance',
        'title':        'Organizational Conflict of Interest',
        'far_citations':['FAR 9.5', 'FAR 52.209-7'],
        'scenario': '''
Your company is bidding on a $50M systems integration contract.
You discover that your VP of Business Development previously worked
for the government agency issuing the RFP and was involved in
developing the requirements for this exact procurement.
He has been leading your proposal effort.

What are the issues and what do you do?
        '''.strip(),
        'key_points': [
            'Organizational Conflict of Interest (OCI) under FAR 9.5',
            'Impaired objectivity or unfair competitive advantage',
            'VP involvement in requirements = access to non-public info',
            'Must disclose to contracting officer immediately',
            'Failure to disclose can result in contract disqualification',
            'Remove VP from proposal effort immediately',
            'Engage ethics/legal counsel',
            'Assess whether OCI is mitigable',
            'FAR 9.503 — contractor must identify and avoid OCI',
            'Revolving door restrictions may also apply'
        ],
        'far_framework': '''
FAR 9.5: OCI exists when VP had access to non-public requirements
data. Unfair competitive advantage. Disclose to CO immediately.
Remove VP from proposal. Assess mitigation options. Engage counsel.
Non-disclosure risk: contract disqualification or termination.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'What is an organizational conflict of '
                       'interest and how do you handle it?'
    },

    {
        'id':           17,
        'domain':       'Ethics and Compliance',
        'title':        'Mandatory Disclosure Obligation',
        'far_citations':['FAR 52.203-13', 'FAR 3.1003'],
        'scenario': '''
An employee reports through your ethics hotline that a program
manager has been falsifying timesheets on a CPFF contract —
charging 40 hours per week to the contract when actually working
only 25-30 hours. The PM has done this for approximately 8 months.
You have confirmed the allegation is credible.

What are your legal obligations and what do you do?
        '''.strip(),
        'key_points': [
            'FAR 52.203-13 mandatory disclosure obligation',
            'Must disclose credible evidence of False Claims Act '
            'violations to government within a reasonable time',
            'Timesheet falsification is a FCA violation',
            'Calculate total overbilling — 8 months x ~12 hours/week',
            'Engage outside counsel before disclosure',
            'Conduct internal investigation to confirm facts',
            'Preserve all records — litigation hold',
            'Disclose to agency Inspector General or DOJ',
            'Failure to disclose is itself a FAR violation',
            'Employee whistleblower protections apply',
            'Terminate PM after investigation confirms finding'
        ],
        'far_framework': '''
FAR 52.203-13: mandatory disclosure of credible evidence of FCA
violations. Engage counsel. Investigate. Preserve records.
Disclose to IG or DOJ. Calculate overbilling. Repay. Failure
to disclose is independent FAR violation. Protect whistleblower.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'What is your mandatory disclosure obligation '
                       'under FAR and when does it apply?'
    },

    {
        'id':           18,
        'domain':       'Ethics and Compliance',
        'title':        'Gratuities and Anti-Kickback',
        'far_citations':['FAR 52.203-3', 'FAR 52.203-7',
                         '41 U.S.C. 8702'],
        'scenario': '''
Your procurement manager informs you that a subcontractor has
offered your company's buyer a $500 gift card and tickets to
a professional sports event in exchange for favorable treatment
on an upcoming subcontract award. The buyer reported it
through your ethics hotline.

What do you do and what are the legal issues?
        '''.strip(),
        'key_points': [
            'Anti-Kickback Act violation — 41 U.S.C. 8702',
            'FAR 52.203-7 anti-kickback procedures clause',
            'Must report to government if kickback paid on '
            'government contract',
            'Commend and protect the buyer who reported it',
            'Do not award subcontract to this vendor',
            'Investigate whether any prior awards were tainted',
            'Engage counsel',
            'Self-report to government may be required',
            'Subcontractor may be debarred',
            'Document the incident and your response',
            'Retrain procurement staff on ethics requirements'
        ],
        'far_framework': '''
41 U.S.C. 8702: Anti-Kickback Act prohibits soliciting or
accepting anything of value to influence subcontract award.
FAR 52.203-7: report to government. Protect whistleblower.
Do not award to this vendor. Investigate prior awards. Counsel.
Document. Potential debarment of subcontractor.
        '''.strip(),
        'difficulty':   'Medium',
        'interview_q':  'A subcontractor offers your buyer gifts '
                       'for favorable treatment. What are the '
                       'legal issues and what do you do?'
    },

    # Additional case studies covering remaining domains
    {
        'id':           19,
        'domain':       'Cost Allowability',
        'title':        'Depreciation and CAS 409',
        'far_citations':['FAR 31.205-11', 'CAS 409'],
        'scenario': '''
Your company uses accelerated depreciation for financial statement
purposes on manufacturing equipment. Your CFO wants to use the
same accelerated method for government contract cost accounting
to maximize cost recovery in early years of the asset life.

Is this permissible and what are the CAS requirements?
        '''.strip(),
        'key_points': [
            'CAS 409 governs depreciation for CAS-covered contractors',
            'Method used for financial statements can be used for '
            'contracts if consistently applied',
            'Cannot use different methods for financial vs contract',
            'Accelerated depreciation front-loads cost recovery',
            'Government pays more in early years, less in later years',
            'Must be disclosed in CAS disclosure statement',
            'Consistency is the key CAS 409 requirement',
            'Cannot change methods without ACO approval',
            'Asset must be used in contract performance to be allowable'
        ],
        'far_framework': '''
CAS 409: depreciation method must be consistent between financial
statements and contract cost accounting. Cannot use different
methods. Accelerated depreciation permissible if consistent and
disclosed. Document in CAS disclosure statement. Cannot change
without ACO approval.
        '''.strip(),
        'difficulty':   'Medium',
        'interview_q':  'How do you handle depreciation in your '
                       'indirect cost pools under CAS?'
    },

    {
        'id':           20,
        'domain':       'Indirect Rates and CAS',
        'title':        'CAS Disclosure Statement',
        'far_citations':['CAS 401', 'CAS 402', '48 CFR 9903.202'],
        'scenario': '''
Your company just received its first contract over $50 million,
triggering full CAS coverage for the first time. Your CFO asks
what this means operationally and what you need to do to comply.

Walk through the CAS compliance requirements.
        '''.strip(),
        'key_points': [
            'Full CAS coverage triggered at $50M+ covered contracts',
            'Must submit CAS Disclosure Statement (Form CASB DS-1)',
            'Disclosure statement describes all cost accounting '
            'practices — how costs are measured, assigned, allocated',
            'Must disclose before contract award',
            'Must follow disclosed practices consistently',
            'Changes require advance agreement with ACO',
            'Cost impact of changes must be determined',
            'CAS 401-420 apply to all covered contracts',
            'Noncompliance can result in contract price adjustment',
            'DCAA will audit for CAS compliance'
        ],
        'far_framework': '''
48 CFR 9903.202: full CAS coverage requires CASB DS-1 disclosure
statement describing all cost accounting practices. Submit before
award. Follow disclosed practices. Changes require ACO agreement.
CAS 401-420 all apply. DCAA audits for CAS compliance.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'Your company just became subject to full '
                       'CAS coverage. What does that mean and '
                       'what do you need to do?'
    },

    {
        'id':           21,
        'domain':       'Billing and Contract Types',
        'title':        'T&M Contract — Labor Category Compliance',
        'far_citations':['FAR 16.601', 'FAR 52.232-7'],
        'scenario': '''
On your T&M Navy contract, a senior engineer (billing rate $185/hr)
has been performing work that should be performed by a junior
engineer (billing rate $95/hr) for three months. The work performed
matches the junior labor category description in the contract.
You discover this during an internal audit.

What is the billing issue and what do you do?
        '''.strip(),
        'key_points': [
            'T&M contracts bill at fixed hourly rates by labor category',
            'Must bill at the rate matching the work performed, '
            'not the employee performing it',
            'Overbilling: $185 - $95 = $90/hr x hours worked',
            'Calculate total overbilling for three months',
            'Notify CO and issue credit on next invoice',
            'This may be a False Claims Act issue if willful',
            'Investigate whether systemic or isolated',
            'Implement labor category compliance review',
            'FAR 52.232-7 governs T&M payment',
            'Document corrective actions'
        ],
        'far_framework': '''
FAR 16.601: T&M bills fixed rates by labor category based on
work performed. Senior billing rate for junior work = overbilling.
Calculate overpayment. Notify CO. Issue credit. Investigate scope.
Implement compliance review. Document remediation.
        '''.strip(),
        'difficulty':   'Medium',
        'interview_q':  'What are the billing compliance requirements '
                       'on a T&M contract?'
    },

    {
        'id':           22,
        'domain':       'DCAA Audit',
        'title':        'Accounting System Adequacy',
        'far_citations':['FAR 16.301-3', 'DFARS 252.242-7006',
                         'DCAA CAM 5-1100'],
        'scenario': '''
You are bidding on your first CPFF contract over $2M. The
contracting officer informs you that DCAA must perform a
pre-award accounting system review before award. Your current
accounting system was designed for commercial work and has
never been reviewed by DCAA.

What does DCAA look for and how do you prepare?
        '''.strip(),
        'key_points': [
            'DCAA reviews 18 accounting system criteria per '
            'DFARS 252.242-7006',
            'Must segregate direct from indirect costs',
            'Must identify and exclude unallowable costs',
            'Must accumulate costs by contract',
            'Must have timekeeping system with daily recording',
            'Must have labor distribution to contracts',
            'Must have system for identifying cost transfers',
            'Inadequate system = contract may not be awarded',
            'Significant deficiencies can result in withheld payments',
            'Prepare gap analysis against 18 criteria',
            'Engage consultant if significant gaps exist'
        ],
        'far_framework': '''
DFARS 252.242-7006: 18 accounting system adequacy criteria.
Must segregate direct/indirect, identify unallowable, accumulate
by contract, timekeeping daily. Conduct gap analysis. Remediate
before DCAA review. Inadequate system blocks CPFF award.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'What does DCAA look for in an accounting '
                       'system adequacy review?'
    },

    {
        'id':           23,
        'domain':       'Forward Pricing',
        'title':        'Should-Cost Analysis',
        'far_citations':['FAR 15.407-4', 'FAR 15.404-1'],
        'scenario': '''
The government has requested a should-cost review of your proposal
for a $45M sole source development contract. This is your first
experience with a formal should-cost analysis. The PCO says the
government team will spend two weeks on-site reviewing your
cost proposal in detail.

What is a should-cost review and how do you prepare?
        '''.strip(),
        'key_points': [
            'Should-cost: government analysis of what contract '
            'should cost if efficiently performed',
            'Different from cost realism — should-cost challenges '
            'efficiencies, not just reasonableness',
            'Government team reviews labor rates, labor hours, '
            'material costs, overhead rates',
            'Prepare detailed cost build-up documentation',
            'Be ready to defend every significant cost element',
            'Government may challenge overhead rates as too high',
            'Labor hour estimates may be challenged as padded',
            'Result: government position may be significantly below '
            'your proposal',
            'Negotiation follows should-cost review',
            'Have technical experts available to defend hours'
        ],
        'far_framework': '''
FAR 15.407-4: should-cost analysis evaluates efficiency and
economy. Government challenges labor hours, rates, overhead.
Prepare detailed documentation for every cost element. Have
technical staff available. Expect government position below
proposal. Negotiation follows.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'What is a should-cost analysis and how '
                       'is it different from cost realism?'
    },

    {
        'id':           24,
        'domain':       'Ethics and Compliance',
        'title':        'Contractor Business Ethics Program',
        'far_citations':['FAR 52.203-13', 'FAR 3.1004'],
        'scenario': '''
Your company has just crossed $10M in government contracts,
triggering the FAR 52.203-13 contractor code of business ethics
and conduct requirement. Your CEO asks what you need to implement
and what the ongoing obligations are.

Walk through the requirements.
        '''.strip(),
        'key_points': [
            'FAR 52.203-13 requires written code of ethics',
            'Employee ethics training within 90 days of contract award',
            'Ethics hotline/reporting mechanism required',
            'Internal controls system required',
            'Mandatory disclosure of credible evidence of violations',
            'Applies to contracts over $10M with performance '
            'over 120 days',
            'Poster must be displayed',
            'Annual ethics training for all employees',
            'Ethics officer or point of contact required',
            'Subcontractors over $10M must also comply'
        ],
        'far_framework': '''
FAR 52.203-13: written code, ethics training within 90 days,
hotline, internal controls, mandatory disclosure. Applies to
$10M+ contracts over 120 days. Display poster. Annual training.
Ethics officer. Flow down to $10M+ subcontractors.
        '''.strip(),
        'difficulty':   'Medium',
        'interview_q':  'What does FAR 52.203-13 require and '
                       'when does it apply?'
    },

    {
        'id':           25,
        'domain':       'Cost Allowability',
        'title':        'Pension and Deferred Compensation',
        'far_citations':['FAR 31.205-6', 'CAS 412', 'CAS 413'],
        'scenario': '''
Your company maintains a defined benefit pension plan and a
deferred compensation arrangement for senior executives. Your
CFO asks how pension costs are measured and assigned to
government contracts, and whether the deferred comp is allowable.

Walk through the cost accounting treatment.
        '''.strip(),
        'key_points': [
            'CAS 412 governs pension cost measurement and assignment',
            'Pension cost is actuarially determined — not cash funding',
            'Must use consistent actuarial cost method',
            'Pension cost assigned to period in which assignable',
            'CAS 413 covers pension cost adjustment for '
            'segment closing or plan termination',
            'Deferred comp is allowable if part of total compensation '
            'within the statutory cap',
            'Deferred comp counts toward executive comp cap',
            'Must be funded within 6 months of year-end',
            'Above-market interest on deferred comp may be unallowable',
            'Actuarial assumptions must be reasonable'
        ],
        'far_framework': '''
CAS 412: pension cost is actuarially measured, not cash funding.
Consistent actuarial method required. Deferred comp counts toward
executive cap per FAR 31.205-6(p). Must be funded timely.
Above-market interest component may be unallowable. Actuarial
assumptions subject to DCAA review.
        '''.strip(),
        'difficulty':   'Hard',
        'interview_q':  'How do you handle pension and deferred '
                       'compensation costs in your government '
                       'contract cost accounting?'
    },
]