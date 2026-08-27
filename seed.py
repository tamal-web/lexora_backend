"""
Seed script — creates the SQLite database, all tables, and inserts the
full set of fixture data translated from the TypeScript seed file.

Run from the backend/ directory:
    python seed.py
"""

from datetime import datetime
from sqlmodel import Session

from db import create_db_and_tables, engine
from models import (
    BillingArrangement,
    BillingMethod,
    BillingFrequency,
    BillingRate,
    Client,
    Deadline,
    DeadlinePriority,
    DeadlineStatus,
    DeadlineType,
    Document,
    DocumentStatus,
    DocumentType,
    DocumentVersion,
    Expense,
    FeeStatus,
    Firm,
    FirmRole,
    Invoice,
    InvoiceLineItem,
    InvoiceStatus,
    LineItemType,
    Matter,
    MatterAssignment,
    MatterStatus,
    MatterType,
    Payment,
    PaymentMethod,
    TimeEntry,
    TimeEntryStatus,
    User,
)


def d(s: str) -> datetime:
    """Parse an ISO date string into a datetime."""
    return datetime.fromisoformat(s)


# ---------------------------------------------------------------------------
# Seed data
# ---------------------------------------------------------------------------

firm = Firm(
    id="firm_001",
    name="Bhatt Sinha IP Partners",
    created_at=d("2015-04-01"),
)

users = [
    User(id="usr_001", firm_id="firm_001", name="Meera Sinha",   email="meera.sinha@bhattsinha.law",   title="Partner, Patents",    is_active=True),
    User(id="usr_002", firm_id="firm_001", name="Daniel Okafor", email="daniel.okafor@bhattsinha.law", title="Senior Associate",     is_active=True),
    User(id="usr_003", firm_id="firm_001", name="Anjali Bhatt",  email="anjali.bhatt@bhattsinha.law",  title="Partner, Trademarks",  is_active=True),
    User(id="usr_004", firm_id="firm_001", name="Priya Raman",   email="priya.raman@bhattsinha.law",   title="Of Counsel",           is_active=True),
    User(id="usr_005", firm_id="firm_001", name="Rohan Dutta",   email="rohan.dutta@bhattsinha.law",   title="Paralegal",            is_active=True),
    User(id="usr_006", firm_id="firm_001", name="Elena Vogt",    email="elena.vogt@bhattsinha.law",    title="Docketing Clerk",      is_active=True),
    User(id="usr_007", firm_id="firm_001", name="Karan Mehta",   email="karan.mehta@bhattsinha.law",   title="Paralegal",            is_active=True),
    User(id="usr_008", firm_id="firm_001", name="Yuki Tanaka",   email="yuki.tanaka@foreign-assoc.jp", title="Foreign Associate",    is_active=True),
]

clients = [
    Client(id="cli_014", firm_id="firm_001", name="NeuraCompress Inc.",       primary_contact_name="Aditi Rao",     primary_contact_email="aditi@neuracompress.ai", primary_contact_phone="+1-415-555-0142"),
    Client(id="cli_009", firm_id="firm_001", name="VoltCell Automotive GmbH", primary_contact_name="Felix Brandt",  primary_contact_email="f.brandt@voltcell.de",   primary_contact_phone="+49-30-555-0198"),
    Client(id="cli_002", firm_id="firm_001", name="Desyn Studio",             primary_contact_name="Tamal Krishna", primary_contact_email="tamal@desynstudio.com",  primary_contact_phone="+91-98765-43210"),
    Client(id="cli_021", firm_id="firm_001", name="CertChain Labs",           primary_contact_name="Ishaan Verma",  primary_contact_email="ishaan@certchain.io",    primary_contact_phone="+91-99887-66554"),
    Client(id="cli_006", firm_id="firm_001", name="UpDesk Furnishings LLC",   primary_contact_name="Rachel Kim",    primary_contact_email="rachel@updesk.com",      primary_contact_phone="+1-312-555-0173"),
    Client(id="cli_003", firm_id="firm_001", name="SolTile Renewables",       primary_contact_name="Grace Muthoni", primary_contact_email="grace@soltile.co",       primary_contact_phone="+254-70-555-0121"),
    Client(id="cli_030", firm_id="firm_001", name="Verity AI Labs",           primary_contact_name="Sam Okonkwo",   primary_contact_email="sam@verityai.dev",       primary_contact_phone="+1-628-555-0110"),
]

matters = [
    Matter(
        id="mat_001", firm_id="firm_001", matter_number="US-2024-0142",
        title="Adaptive Neural Compression Codec",
        desc="Utility patent application for a lossy compression method using learned latent priors",
        type=MatterType.PATENT_UTILITY, status=MatterStatus.PENDING,
        client_id="cli_014",
        priority_date=d("2023-11-02"), filing_date=d("2024-01-15"),
        publication_date=d("2024-07-18"),
        country="US", jurisdiction="USPTO", art_unit="2129", examiner="T. Falkowski",
        application_number="18/402,331", publication_number="US2024/0231145A1",
        classes=["G06N 3/08", "H03M 7/30"],
        tags=["ai", "priority-client", "prosecution-active"],
        estimated_value=45000, billing_code="PAT-UTL-STD", is_archived=False,
        created_at=d("2023-11-05"), updated_at=d("2026-06-20"),
    ),
    Matter(
        id="mat_002", firm_id="firm_001", matter_number="EP-2023-0087",
        title="Modular Battery Thermal Management Assembly",
        desc="European validation of PCT application covering EV battery pack cooling architecture",
        type=MatterType.PATENT_UTILITY, status=MatterStatus.CLOSED,
        client_id="cli_009",
        priority_date=d("2022-05-14"), filing_date=d("2023-05-12"),
        publication_date=d("2023-11-16"), grant_date=d("2026-02-04"),
        expiry_date=d("2043-05-12"),
        country="EP", jurisdiction="EPO", examiner="H. Lindqvist",
        application_number="23172044.1", publication_number="EP4273456A1",
        patent_number="EP4273456B1",
        classes=["H01M 10/613", "B60L 58/26"],
        tags=["automotive", "validated-multi-country"],
        estimated_value=120000, billing_code="PAT-UTL-EP", is_archived=False,
        created_at=d("2022-05-20"), updated_at=d("2026-02-10"),
    ),
    Matter(
        id="mat_003", firm_id="firm_001", matter_number="IN-2024-0311",
        title="DESYN \u2014 Word Mark",
        desc="Trademark application for creative agency branding, Class 35 and 42",
        type=MatterType.TRADEMARK_APPLICATION, status=MatterStatus.PENDING,
        client_id="cli_002",
        filing_date=d("2024-03-09"),
        country="IN", jurisdiction="IP India", examiner="S. Kulkarni",
        application_number="5987421",
        classes=["35", "42"],
        tags=["branding", "small-business"],
        estimated_value=8000, billing_code="TM-STD-IN", is_archived=False,
        created_at=d("2024-03-10"), updated_at=d("2026-05-01"),
    ),
    Matter(
        id="mat_004", firm_id="firm_001", matter_number="PCT-2025-0056",
        title="Distributed Ledger Certificate Verification Protocol",
        desc="PCT application covering blockchain-based academic credential verification system",
        type=MatterType.PATENT_PCT, status=MatterStatus.OPEN,
        client_id="cli_021",
        priority_date=d("2024-08-22"), filing_date=d("2025-08-20"),
        country="WO", jurisdiction="WIPO",
        application_number="PCT/IN2025/050612",
        classes=["G06Q 50/20", "H04L 9/32"],
        tags=["blockchain", "edtech", "national-phase-pending"],
        estimated_value=60000, billing_code="PAT-PCT-STD", is_archived=False,
        created_at=d("2024-08-25"), updated_at=d("2026-08-01"),
    ),
    Matter(
        id="mat_005", firm_id="firm_001", matter_number="US-2021-0098",
        title="Ergonomic Foldable Standing Desk Frame",
        desc="Design patent covering ornamental features of a foldable desk frame",
        type=MatterType.PATENT_DESIGN, status=MatterStatus.CLOSED,
        client_id="cli_006",
        filing_date=d("2021-04-02"), publication_date=d("2021-09-14"),
        grant_date=d("2022-01-11"), expiry_date=d("2037-01-11"),
        country="US", jurisdiction="USPTO", art_unit="2913", examiner="R. Delgado",
        application_number="29/781,204", publication_number="US2021/0287654S",
        patent_number="US D945,231 S",
        classes=["D06/601"],
        tags=["furniture", "low-priority"],
        estimated_value=12000, billing_code="PAT-DES-STD", is_archived=False,
        created_at=d("2021-04-05"), updated_at=d("2025-11-19"),
    ),
    Matter(
        id="mat_006", firm_id="firm_001", matter_number="US-2019-0245",
        title="Passive Solar Roof Tile Substrate",
        desc="Utility patent for a roofing substrate integrating passive thermal solar cells",
        type=MatterType.PATENT_UTILITY, status=MatterStatus.ABANDONED,
        client_id="cli_003",
        priority_date=d("2018-06-01"), filing_date=d("2019-05-30"),
        publication_date=d("2019-12-05"), grant_date=d("2020-10-13"),
        expiry_date=d("2026-05-30"), abandonment_date=d("2026-06-01"),
        country="US", jurisdiction="USPTO", art_unit="1794", examiner="M. Osei",
        application_number="16/425,110", publication_number="US2019/0371488A1",
        patent_number="US10,801,224 B2",
        classes=["F24S 25/60"],
        tags=["cleantech", "renewal-lapsed"],
        estimated_value=30000, billing_code="PAT-UTL-STD", is_archived=True,
        created_at=d("2019-06-02"), updated_at=d("2026-06-01"),
    ),
    Matter(
        id="mat_007", firm_id="firm_001", matter_number="JP-2024-0019",
        title="SUKOON \u2014 Device Mark",
        desc="Japan trademark application for wellness coaching brand, national phase filing",
        type=MatterType.TRADEMARK_APPLICATION, status=MatterStatus.OPEN,
        client_id="cli_002",
        priority_date=d("2023-10-04"), filing_date=d("2024-04-01"),
        country="JP", jurisdiction="JPO",
        application_number="2024-039812",
        classes=["41", "44"],
        tags=["wellness", "international-expansion"],
        estimated_value=6000, billing_code="TM-STD-JP", is_archived=False,
        created_at=d("2024-04-02"), updated_at=d("2026-03-15"),
    ),
    Matter(
        id="mat_008", firm_id="firm_001", matter_number="US-2025-0203",
        title="Real-Time LLM Hallucination Audit Trail System",
        desc="Provisional-to-nonprovisional utility application for auditing generative model outputs",
        type=MatterType.PATENT_PROVISIONAL, status=MatterStatus.OPEN,
        client_id="cli_030",
        priority_date=d("2025-02-11"),
        country="US", jurisdiction="USPTO",
        classes=["G06N 20/00"],
        tags=["ai", "provisional-conversion-due"],
        estimated_value=40000, billing_code="PAT-UTL-STD", is_archived=False,
        created_at=d("2025-02-12"), updated_at=d("2026-08-05"),
    ),
]

matter_assignments = [
    MatterAssignment(id="ma_001", matter_id="mat_001", user_id="usr_001", user_name="Meera Sinha",   role=FirmRole.RESPONSIBLE_ATTORNEY, created_at=d("2023-11-05")),
    MatterAssignment(id="ma_002", matter_id="mat_001", user_id="usr_001", user_name="Meera Sinha",   role=FirmRole.BILLING_ATTORNEY,     created_at=d("2023-11-05")),
    MatterAssignment(id="ma_003", matter_id="mat_001", user_id="usr_005", user_name="Rohan Dutta",   role=FirmRole.PARALEGAL,            created_at=d("2023-11-05")),
    MatterAssignment(id="ma_004", matter_id="mat_002", user_id="usr_002", user_name="Daniel Okafor", role=FirmRole.RESPONSIBLE_ATTORNEY, created_at=d("2022-05-20")),
    MatterAssignment(id="ma_005", matter_id="mat_002", user_id="usr_004", user_name="Priya Raman",   role=FirmRole.BILLING_ATTORNEY,     created_at=d("2022-05-20")),
    MatterAssignment(id="ma_006", matter_id="mat_002", user_id="usr_006", user_name="Elena Vogt",    role=FirmRole.PARALEGAL,            created_at=d("2022-05-20")),
    MatterAssignment(id="ma_007", matter_id="mat_003", user_id="usr_003", user_name="Anjali Bhatt",  role=FirmRole.RESPONSIBLE_ATTORNEY, created_at=d("2024-03-10")),
    MatterAssignment(id="ma_008", matter_id="mat_003", user_id="usr_003", user_name="Anjali Bhatt",  role=FirmRole.BILLING_ATTORNEY,     created_at=d("2024-03-10")),
    MatterAssignment(id="ma_009", matter_id="mat_003", user_id="usr_007", user_name="Karan Mehta",   role=FirmRole.PARALEGAL,            created_at=d("2024-03-10")),
    MatterAssignment(id="ma_010", matter_id="mat_004", user_id="usr_001", user_name="Meera Sinha",   role=FirmRole.RESPONSIBLE_ATTORNEY, created_at=d("2024-08-25")),
    MatterAssignment(id="ma_011", matter_id="mat_004", user_id="usr_001", user_name="Meera Sinha",   role=FirmRole.BILLING_ATTORNEY,     created_at=d("2024-08-25")),
    MatterAssignment(id="ma_012", matter_id="mat_004", user_id="usr_005", user_name="Rohan Dutta",   role=FirmRole.PARALEGAL,            created_at=d("2024-08-25")),
    MatterAssignment(id="ma_013", matter_id="mat_004", user_id="usr_007", user_name="Karan Mehta",   role=FirmRole.CASE_MANAGER,         created_at=d("2025-01-10")),
    MatterAssignment(id="ma_014", matter_id="mat_005", user_id="usr_002", user_name="Daniel Okafor", role=FirmRole.RESPONSIBLE_ATTORNEY, created_at=d("2021-04-05")),
    MatterAssignment(id="ma_015", matter_id="mat_005", user_id="usr_002", user_name="Daniel Okafor", role=FirmRole.BILLING_ATTORNEY,     created_at=d("2021-04-05")),
    MatterAssignment(id="ma_016", matter_id="mat_005", user_id="usr_006", user_name="Elena Vogt",    role=FirmRole.PARALEGAL,            created_at=d("2021-04-05")),
    MatterAssignment(id="ma_017", matter_id="mat_006", user_id="usr_004", user_name="Priya Raman",   role=FirmRole.RESPONSIBLE_ATTORNEY, created_at=d("2019-06-02")),
    MatterAssignment(id="ma_018", matter_id="mat_006", user_id="usr_004", user_name="Priya Raman",   role=FirmRole.BILLING_ATTORNEY,     created_at=d("2019-06-02")),
    MatterAssignment(id="ma_019", matter_id="mat_006", user_id="usr_007", user_name="Karan Mehta",   role=FirmRole.PARALEGAL,            created_at=d("2019-06-02")),
    MatterAssignment(id="ma_020", matter_id="mat_007", user_id="usr_003", user_name="Anjali Bhatt",  role=FirmRole.RESPONSIBLE_ATTORNEY, created_at=d("2024-04-02")),
    MatterAssignment(id="ma_021", matter_id="mat_007", user_id="usr_003", user_name="Anjali Bhatt",  role=FirmRole.BILLING_ATTORNEY,     created_at=d("2024-04-02")),
    MatterAssignment(id="ma_022", matter_id="mat_007", user_id="usr_008", user_name="Yuki Tanaka",   role=FirmRole.FOREIGN_ASSOCIATE,    created_at=d("2024-04-02")),
    MatterAssignment(id="ma_023", matter_id="mat_008", user_id="usr_001", user_name="Meera Sinha",   role=FirmRole.RESPONSIBLE_ATTORNEY, created_at=d("2025-02-12")),
    MatterAssignment(id="ma_024", matter_id="mat_008", user_id="usr_001", user_name="Meera Sinha",   role=FirmRole.BILLING_ATTORNEY,     created_at=d("2025-02-12")),
    MatterAssignment(id="ma_025", matter_id="mat_008", user_id="usr_005", user_name="Rohan Dutta",   role=FirmRole.PARALEGAL,            created_at=d("2025-02-12")),
]

deadlines = [
    Deadline(
        id="dl_001", matter_id="mat_001",
        title="Respond to Non-Final Office Action",
        description="Examiner cited Wu et al. and Kaplan under §103; draft arguments and claim amendments",
        action_type=DeadlineType.OFFICE_ACTION_RESPONSE, status=DeadlineStatus.DUE_SOON,
        priority=DeadlinePriority.CRITICAL,
        due_date=d("2026-09-22"), reminder_date=d("2026-09-08"), second_reminder_date=d("2026-09-18"),
        assigned_to="usr_001",
        notes="Client wants to preserve broadest claim scope; discuss narrowing fallback with inventor before filing",
        is_court_deadline=False, fee_status=FeeStatus.NA,
        created_at=d("2026-06-22"), updated_at=d("2026-08-01"),
    ),
    Deadline(
        id="dl_002", matter_id="mat_002",
        title="Pay 3rd Year Renewal Fee (EP Validation)",
        description="Annual renewal fee for European granted patent, national validation maintenance",
        action_type=DeadlineType.RENEWAL_MAINTENANCE_FEE, status=DeadlineStatus.UPCOMING,
        priority=DeadlinePriority.STANDARD,
        due_date=d("2027-05-31"), reminder_date=d("2027-04-01"), second_reminder_date=d("2027-05-15"),
        assigned_to="usr_006",
        notes="Confirm client billing PO before remitting fee to EPO",
        is_court_deadline=False,
        fee_amount=610, fee_currency="EUR", fee_status=FeeStatus.UNPAID,
        created_at=d("2026-02-05"), updated_at=d("2026-02-05"),
    ),
    Deadline(
        id="dl_003", matter_id="mat_003",
        title="File Response to Examination Report",
        description="Overcome Section 9(1)(a) descriptiveness objection raised by examiner",
        action_type=DeadlineType.OFFICE_ACTION_RESPONSE, status=DeadlineStatus.OVERDUE,
        priority=DeadlinePriority.CRITICAL,
        due_date=d("2026-08-05"), reminder_date=d("2026-07-20"), second_reminder_date=d("2026-08-01"),
        assigned_to="usr_003",
        notes="Escalated — client slow to provide evidence of acquired distinctiveness; consider extension request",
        is_court_deadline=False, fee_status=FeeStatus.NA,
        created_at=d("2026-05-06"), updated_at=d("2026-08-10"),
    ),
    Deadline(
        id="dl_004", matter_id="mat_004",
        title="PCT National Phase Entry Deadline — India",
        description="30-month deadline to enter national phase before IP India from priority date",
        action_type=DeadlineType.FILING_DEADLINE, status=DeadlineStatus.UPCOMING,
        priority=DeadlinePriority.CRITICAL,
        due_date=d("2027-02-22"), reminder_date=d("2026-12-01"), second_reminder_date=d("2027-01-22"),
        assigned_to="usr_005",
        notes="Client also evaluating US and EP national phase entry — confirm target countries by Nov 2026",
        is_court_deadline=False, fee_status=FeeStatus.NA,
        created_at=d("2025-08-25"), updated_at=d("2026-07-30"),
    ),
    Deadline(
        id="dl_005", matter_id="mat_005",
        title="Pay 7.5-Year Maintenance Fee",
        description="First maintenance fee window for granted design-adjacent utility rights bundle",
        action_type=DeadlineType.RENEWAL_MAINTENANCE_FEE, status=DeadlineStatus.COMPLETED,
        priority=DeadlinePriority.STANDARD,
        due_date=d("2026-01-11"), reminder_date=d("2025-11-01"), second_reminder_date=d("2025-12-15"),
        assigned_to="usr_006", completed_by="usr_002",
        notes="Paid via USPTO EFS-Web, confirmation #MF-2026-004471",
        is_court_deadline=False,
        fee_amount=2000, fee_currency="USD", fee_status=FeeStatus.PAID, fee_paid_date=d("2025-12-20"),
        created_at=d("2025-07-11"), updated_at=d("2025-12-20"),
    ),
    Deadline(
        id="dl_006", matter_id="mat_006",
        title="Confirm Lapse — No Renewal Action",
        description="Patent expired due to non-payment of maintenance fee; record status for archival",
        action_type=DeadlineType.INTERNAL_REVIEW, status=DeadlineStatus.COMPLETED,
        priority=DeadlinePriority.SOFT,
        due_date=d("2026-05-30"), reminder_date=d("2026-04-15"), second_reminder_date=d("2026-05-20"),
        assigned_to="usr_004", completed_by="usr_004",
        notes="Client confirmed in writing they do not wish to pay maintenance fee; matter moved to archived",
        is_court_deadline=False, fee_status=FeeStatus.NA,
        created_at=d("2026-03-01"), updated_at=d("2026-06-01"),
    ),
    Deadline(
        id="dl_007", matter_id="mat_007",
        title="Respond to JPO Notice of Refusal",
        description="Similar mark cited under Article 4(1)(xi); prepare distinguishing argument and possible coexistence letter",
        action_type=DeadlineType.OFFICE_ACTION_RESPONSE, status=DeadlineStatus.DUE_SOON,
        priority=DeadlinePriority.CRITICAL,
        due_date=d("2026-10-10"), reminder_date=d("2026-09-15"), second_reminder_date=d("2026-10-01"),
        assigned_to="usr_008",
        notes="Local counsel in Tokyo drafting response; awaiting cited mark owner contact for coexistence discussion",
        is_court_deadline=False, fee_status=FeeStatus.NA,
        created_at=d("2026-07-10"), updated_at=d("2026-08-02"),
    ),
    Deadline(
        id="dl_008", matter_id="mat_008",
        title="File Nonprovisional Before Provisional Expires",
        description="12-month deadline to convert provisional filing to nonprovisional utility application",
        action_type=DeadlineType.STATUTORY_BAR_DATE, status=DeadlineStatus.OVERDUE,
        priority=DeadlinePriority.CRITICAL,
        due_date=d("2026-02-11"), reminder_date=d("2025-12-15"), second_reminder_date=d("2026-01-25"),
        assigned_to="usr_001",
        notes="Full spec drafted, pending final inventor review and figures from illustrator",
        is_court_deadline=False,
        fee_amount=1820, fee_currency="USD", fee_status=FeeStatus.UNPAID,
        created_at=d("2025-02-12"), updated_at=d("2026-08-05"),
    ),
    Deadline(
        id="dl_009", matter_id="mat_001",
        title="Extension of Time Request (1-Month)",
        description="File petition for extension in case Office Action response is not ready by due date",
        action_type=DeadlineType.FILING_DEADLINE, status=DeadlineStatus.DOCKETED,
        priority=DeadlinePriority.SOFT,
        due_date=d("2026-09-22"), reminder_date=d("2026-09-15"),
        assigned_to="usr_005",
        notes="Contingency only — file if primary OA response cannot be finalized in time",
        is_court_deadline=False,
        fee_amount=220, fee_currency="USD", fee_status=FeeStatus.UNPAID,
        created_at=d("2026-08-01"), updated_at=d("2026-08-01"),
    ),
    Deadline(
        id="dl_010", matter_id="mat_002",
        title="Opposition Period Monitoring — Close Out",
        description="Monitor and confirm no third-party opposition filed within EPO 9-month opposition window",
        action_type=DeadlineType.INTERNAL_REVIEW, status=DeadlineStatus.DOCKETED,
        priority=DeadlinePriority.STANDARD,
        due_date=d("2026-11-04"), reminder_date=d("2026-10-01"), second_reminder_date=d("2026-10-25"),
        assigned_to="usr_002",
        notes="No opposition filed as of last EPO register check on Aug 8",
        is_court_deadline=True, fee_status=FeeStatus.NA,
        created_at=d("2026-02-04"), updated_at=d("2026-08-08"),
    ),
]

billing_rates = [
    BillingRate(id="rate_001", firm_id="firm_001", user_id="usr_001",                             hourly_rate=450, currency="USD", effective_from=d("2026-01-01"), created_at=d("2025-12-15")),
    BillingRate(id="rate_002", firm_id="firm_001", user_id="usr_001", client_id="cli_014",        hourly_rate=475, currency="USD", effective_from=d("2026-01-01"), created_at=d("2025-12-15")),
    BillingRate(id="rate_003", firm_id="firm_001", user_id="usr_002",                             hourly_rate=350, currency="USD", effective_from=d("2026-01-01"), created_at=d("2025-12-15")),
    BillingRate(id="rate_004", firm_id="firm_001", user_id="usr_003",                             hourly_rate=425, currency="USD", effective_from=d("2026-01-01"), created_at=d("2025-12-15")),
    BillingRate(id="rate_005", firm_id="firm_001", user_id="usr_004",                             hourly_rate=400, currency="USD", effective_from=d("2026-01-01"), created_at=d("2025-12-15")),
    BillingRate(id="rate_006", firm_id="firm_001", user_id="usr_005",                             hourly_rate=175, currency="USD", effective_from=d("2026-01-01"), created_at=d("2025-12-15")),
    BillingRate(id="rate_007", firm_id="firm_001", user_id="usr_007",                             hourly_rate=160, currency="USD", effective_from=d("2026-01-01"), created_at=d("2025-12-15")),
    BillingRate(id="rate_008", firm_id="firm_001", user_id="usr_008",                             hourly_rate=300, currency="USD", effective_from=d("2026-01-01"), created_at=d("2025-12-15")),
]

billing_arrangements = [
    BillingArrangement(id="ba_001", matter_id="mat_001", method=BillingMethod.HOURLY,   currency="USD", hourly_rate=475,              billing_cap=15000, billing_frequency=BillingFrequency.MONTHLY,   created_at=d("2025-12-20"), updated_at=d("2026-01-01")),
    BillingArrangement(id="ba_002", matter_id="mat_002", method=BillingMethod.HOURLY,   currency="EUR", hourly_rate=380,                                 billing_frequency=BillingFrequency.QUARTERLY,  created_at=d("2025-01-10"), updated_at=d("2026-01-01")),
    BillingArrangement(id="ba_003", matter_id="mat_003", method=BillingMethod.FLAT_FEE, currency="INR", flat_fee=85000,                                  billing_frequency=BillingFrequency.ON_DEMAND,  created_at=d("2025-02-01"), updated_at=d("2026-01-01")),
    BillingArrangement(id="ba_004", matter_id="mat_004", method=BillingMethod.RETAINER, currency="USD", hourly_rate=475, retainer_amount=10000,           billing_frequency=BillingFrequency.MONTHLY,   created_at=d("2025-09-01"), updated_at=d("2026-01-01")),
    BillingArrangement(id="ba_005", matter_id="mat_007", method=BillingMethod.HOURLY,   currency="USD", hourly_rate=425,              billing_cap=8000,  billing_frequency=BillingFrequency.MONTHLY,   created_at=d("2025-01-15"), updated_at=d("2026-01-01")),
    BillingArrangement(id="ba_006", matter_id="mat_008", method=BillingMethod.FLAT_FEE, currency="USD", flat_fee=6500,                                   billing_frequency=BillingFrequency.ON_DEMAND,  created_at=d("2026-02-01"), updated_at=d("2026-02-01")),
]

# Invoices must be inserted before time_entries/expenses that reference them
invoices = [
    Invoice(id="inv_001", firm_id="firm_001", client_id="cli_014", invoice_number="INV-2026-0041", issue_date=d("2026-08-12"), due_date=d("2026-09-11"), subtotal=3020,   tax=0, discount=0,   total=3020,   amount_paid=1510, balance_due=1510,   status=InvoiceStatus.PARTIALLY_PAID, notes="August 2026 patent prosecution services",           created_at=d("2026-08-12"), updated_at=d("2026-08-20")),
    Invoice(id="inv_002", firm_id="firm_001", client_id="cli_009", invoice_number="INV-2026-0042", issue_date=d("2026-07-31"), due_date=d("2026-08-30"), subtotal=1425,   tax=0, discount=0,   total=1425,   amount_paid=1425, balance_due=0,      status=InvoiceStatus.PAID,            notes="Q3 European validation and patent maintenance work", created_at=d("2026-07-31"), updated_at=d("2026-08-18")),
    Invoice(id="inv_003", firm_id="firm_001", client_id="cli_002", invoice_number="INV-2026-0043", issue_date=d("2026-08-07"), due_date=d("2026-08-22"), subtotal=2757.5, tax=0, discount=0,   total=2757.5, amount_paid=0,    balance_due=2757.5, status=InvoiceStatus.OVERDUE,          notes="Trademark examination response services",            created_at=d("2026-08-07"), updated_at=d("2026-08-23")),
    Invoice(id="inv_004", firm_id="firm_001", client_id="cli_006", invoice_number="INV-2026-0044", issue_date=d("2026-08-01"), due_date=d("2026-08-31"), subtotal=2400,   tax=0, discount=150, total=2250,   amount_paid=0,    balance_due=2250,   status=InvoiceStatus.SENT,            notes="Patent portfolio management and advisory services",  created_at=d("2026-08-01"), updated_at=d("2026-08-01")),
    Invoice(id="inv_005", firm_id="firm_001", client_id="cli_003", invoice_number="INV-2026-0045", issue_date=d("2026-06-01"), due_date=d("2026-06-30"), subtotal=1850,   tax=0, discount=0,   total=1850,   amount_paid=1850, balance_due=0,      status=InvoiceStatus.PAID,            notes="Final matter review and closure services",           created_at=d("2026-06-01"), updated_at=d("2026-06-25")),
    Invoice(id="inv_006", firm_id="firm_001", client_id="cli_021", invoice_number="INV-2026-0046", issue_date=d("2026-08-01"), due_date=d("2026-08-31"), subtotal=5000,   tax=0, discount=0,   total=5000,   amount_paid=5000, balance_due=0,      status=InvoiceStatus.PAID,            notes="Retainer replenishment",                             created_at=d("2026-08-01"), updated_at=d("2026-08-08")),
]

time_entries = [
    TimeEntry(id="te_001", firm_id="firm_001", matter_id="mat_001", user_id="usr_001", date=d("2026-08-03"), hours=2.5,  rate=475, amount=1187.5, description="Reviewed examiner's non-final office action and cited references",         status=TimeEntryStatus.BILLED,   invoice_id="inv_001", created_at=d("2026-08-03"), updated_at=d("2026-08-05")),
    TimeEntry(id="te_002", firm_id="firm_001", matter_id="mat_001", user_id="usr_001", date=d("2026-08-06"), hours=3.0,  rate=475, amount=1425,   description="Prepared claim amendment strategy and response arguments",                  status=TimeEntryStatus.BILLED,   invoice_id="inv_001", created_at=d("2026-08-06"), updated_at=d("2026-08-10")),
    TimeEntry(id="te_003", firm_id="firm_001", matter_id="mat_001", user_id="usr_005", date=d("2026-08-07"), hours=1.5,  rate=175, amount=262.5,  description="Patent file review and prior-art document organization",                   status=TimeEntryStatus.BILLED,   invoice_id="inv_001", created_at=d("2026-08-07"), updated_at=d("2026-08-10")),
    TimeEntry(id="te_004", firm_id="firm_001", matter_id="mat_001", user_id="usr_001", date=d("2026-08-20"), hours=1.0,  rate=475, amount=475,    description="Call with inventor regarding fallback claim scope",                        status=TimeEntryStatus.UNBILLED, invoice_id=None,      created_at=d("2026-08-20"), updated_at=d("2026-08-20")),
    TimeEntry(id="te_005", firm_id="firm_001", matter_id="mat_002", user_id="usr_002", date=d("2026-07-10"), hours=2.0,  rate=380, amount=760,    description="Reviewed European validation and renewal status",                         status=TimeEntryStatus.BILLED,   invoice_id="inv_002", created_at=d("2026-07-10"), updated_at=d("2026-07-15")),
    TimeEntry(id="te_006", firm_id="firm_001", matter_id="mat_002", user_id="usr_004", date=d("2026-07-15"), hours=1.5,  rate=380, amount=570,    description="Client advisory call concerning European maintenance strategy",            status=TimeEntryStatus.BILLED,   invoice_id="inv_002", created_at=d("2026-07-15"), updated_at=d("2026-07-20")),
    TimeEntry(id="te_007", firm_id="firm_001", matter_id="mat_003", user_id="usr_003", date=d("2026-08-04"), hours=1.5,  rate=425, amount=637.5,  description="Reviewed examination report and prepared response strategy",              status=TimeEntryStatus.BILLED,   invoice_id="inv_003", created_at=d("2026-08-04"), updated_at=d("2026-08-06")),
    TimeEntry(id="te_008", firm_id="firm_001", matter_id="mat_003", user_id="usr_007", date=d("2026-08-05"), hours=2.0,  rate=160, amount=320,    description="Trademark search and evidence collection",                               status=TimeEntryStatus.BILLED,   invoice_id="inv_003", created_at=d("2026-08-05"), updated_at=d("2026-08-06")),
    TimeEntry(id="te_009", firm_id="firm_001", matter_id="mat_004", user_id="usr_001", date=d("2026-08-12"), hours=2.5,  rate=475, amount=1187.5, description="Reviewed PCT national-phase strategy with client",                       status=TimeEntryStatus.UNBILLED, invoice_id=None,      created_at=d("2026-08-12"), updated_at=d("2026-08-12")),
    TimeEntry(id="te_010", firm_id="firm_001", matter_id="mat_004", user_id="usr_005", date=d("2026-08-15"), hours=3.0,  rate=175, amount=525,    description="Prepared national-phase filing checklist and deadline review",            status=TimeEntryStatus.UNBILLED, invoice_id=None,      created_at=d("2026-08-15"), updated_at=d("2026-08-15")),
    TimeEntry(id="te_011", firm_id="firm_001", matter_id="mat_007", user_id="usr_003", date=d("2026-08-10"), hours=1.75, rate=425, amount=743.75, description="Reviewed JPO refusal and coordinated response strategy",                  status=TimeEntryStatus.UNBILLED, invoice_id=None,      created_at=d("2026-08-10"), updated_at=d("2026-08-10")),
    TimeEntry(id="te_012", firm_id="firm_001", matter_id="mat_008", user_id="usr_001", date=d("2026-08-18"), hours=2.0,  rate=475, amount=950,    description="Reviewed provisional specification and nonprovisional filing strategy",   status=TimeEntryStatus.UNBILLED, invoice_id=None,      created_at=d("2026-08-18"), updated_at=d("2026-08-18")),
]

expenses = [
    Expense(id="exp_001", firm_id="firm_001", matter_id="mat_001", user_id="usr_005", date=d("2026-08-07"), description="Patent document retrieval and certified copies",       category="FILING / DOCUMENT FEES", amount=145,  currency="USD", is_billable=True,  invoice_id="inv_001", receipt_url="/receipts/exp_001.pdf", created_at=d("2026-08-07")),
    Expense(id="exp_002", firm_id="firm_001", matter_id="mat_002", user_id="usr_006", date=d("2026-07-12"), description="EPO registry and certified document retrieval",         category="DOCUMENT FEES",          amount=95,   currency="EUR", is_billable=True,  invoice_id="inv_002", receipt_url="/receipts/exp_002.pdf", created_at=d("2026-07-12")),
    Expense(id="exp_003", firm_id="firm_001", matter_id="mat_003", user_id="usr_007", date=d("2026-08-05"), description="Trademark evidence search service",                    category="RESEARCH",               amount=1800, currency="INR", is_billable=True,  invoice_id="inv_003", receipt_url="/receipts/exp_003.pdf", created_at=d("2026-08-05")),
    Expense(id="exp_004", firm_id="firm_001", matter_id="mat_004", user_id="usr_005", date=d("2026-08-16"), description="Certified translation of inventor declaration",         category="TRANSLATION",            amount=420,  currency="USD", is_billable=True,  invoice_id=None,      receipt_url="/receipts/exp_004.pdf", created_at=d("2026-08-16")),
    Expense(id="exp_005", firm_id="firm_001", matter_id="mat_007", user_id="usr_008", date=d("2026-08-11"), description="Tokyo local counsel document handling fee",             category="FOREIGN COUNSEL",        amount=275,  currency="USD", is_billable=True,  invoice_id=None,      receipt_url="/receipts/exp_005.pdf", created_at=d("2026-08-11")),
    Expense(id="exp_006", firm_id="firm_001", matter_id="mat_001", user_id="usr_005", date=d("2026-08-18"), description="Internal administrative expense - not client billable",category="ADMINISTRATIVE",         amount=35,   currency="USD", is_billable=False, invoice_id=None,      receipt_url=None,                    created_at=d("2026-08-18")),
]

invoice_line_items = [
    InvoiceLineItem(id="li_001", invoice_id="inv_001", matter_id="mat_001", description="Office action review and prior-art analysis",         quantity=2.5, unit_price=475,  amount=1187.5, type=LineItemType.TIME,     time_entry_id="te_001", expense_id=None),
    InvoiceLineItem(id="li_002", invoice_id="inv_001", matter_id="mat_001", description="Claim amendment strategy and response preparation",    quantity=3,   unit_price=475,  amount=1425,   type=LineItemType.TIME,     time_entry_id="te_002", expense_id=None),
    InvoiceLineItem(id="li_003", invoice_id="inv_001", matter_id="mat_001", description="Patent document retrieval and certified copies",       quantity=1,   unit_price=145,  amount=145,    type=LineItemType.EXPENSE,  time_entry_id=None,     expense_id="exp_001"),
    InvoiceLineItem(id="li_004", invoice_id="inv_001", matter_id="mat_001", description="Patent file review and document organization",         quantity=1.5, unit_price=175,  amount=262.5,  type=LineItemType.TIME,     time_entry_id="te_003", expense_id=None),
    InvoiceLineItem(id="li_005", invoice_id="inv_002", matter_id="mat_002", description="European validation and renewal review",               quantity=2,   unit_price=380,  amount=760,    type=LineItemType.TIME,     time_entry_id="te_005", expense_id=None),
    InvoiceLineItem(id="li_006", invoice_id="inv_002", matter_id="mat_002", description="Client advisory call",                                 quantity=1.5, unit_price=380,  amount=570,    type=LineItemType.TIME,     time_entry_id="te_006", expense_id=None),
    InvoiceLineItem(id="li_007", invoice_id="inv_002", matter_id="mat_002", description="EPO registry document retrieval",                      quantity=1,   unit_price=95,   amount=95,     type=LineItemType.EXPENSE,  time_entry_id=None,     expense_id="exp_002"),
    InvoiceLineItem(id="li_008", invoice_id="inv_003", matter_id="mat_003", description="Examination report review and response strategy",      quantity=1.5, unit_price=425,  amount=637.5,  type=LineItemType.TIME,     time_entry_id="te_007", expense_id=None),
    InvoiceLineItem(id="li_009", invoice_id="inv_003", matter_id="mat_003", description="Trademark search and evidence collection",             quantity=2,   unit_price=160,  amount=320,    type=LineItemType.TIME,     time_entry_id="te_008", expense_id=None),
    InvoiceLineItem(id="li_010", invoice_id="inv_003", matter_id="mat_003", description="Trademark evidence search service",                    quantity=1,   unit_price=1800, amount=1800,   type=LineItemType.EXPENSE,  time_entry_id=None,     expense_id="exp_003"),
    InvoiceLineItem(id="li_011", invoice_id="inv_004", matter_id="mat_005", description="Patent portfolio management - August",                 quantity=1,   unit_price=2400, amount=2400,   type=LineItemType.FLAT_FEE, time_entry_id=None,     expense_id=None),
    InvoiceLineItem(id="li_012", invoice_id="inv_005", matter_id="mat_006", description="Matter closure and final patent status review",        quantity=3.5, unit_price=400,  amount=1400,   type=LineItemType.TIME,     time_entry_id=None,     expense_id=None),
    InvoiceLineItem(id="li_013", invoice_id="inv_005", matter_id="mat_006", description="Client reporting and file archival",                   quantity=450, unit_price=1,    amount=450,    type=LineItemType.OTHER,    time_entry_id=None,     expense_id=None),
    InvoiceLineItem(id="li_014", invoice_id="inv_006", matter_id="mat_004", description="Monthly retainer replenishment",                       quantity=1,   unit_price=5000, amount=5000,   type=LineItemType.FLAT_FEE, time_entry_id=None,     expense_id=None),
]

payments = [
    Payment(id="pay_001", firm_id="firm_001", invoice_id="inv_001", client_id="cli_014", amount=1510, currency="USD", payment_date=d("2026-08-20"), method=PaymentMethod.BANK_TRANSFER, reference="WIRE-NC-20260820-01", notes="Partial payment against August invoice", created_at=d("2026-08-20")),
    Payment(id="pay_002", firm_id="firm_001", invoice_id="inv_002", client_id="cli_009", amount=1425, currency="EUR", payment_date=d("2026-08-18"), method=PaymentMethod.BANK_TRANSFER, reference="VC-EUR-88142",        notes="Paid in full",                          created_at=d("2026-08-18")),
    Payment(id="pay_003", firm_id="firm_001", invoice_id="inv_005", client_id="cli_003", amount=1850, currency="USD", payment_date=d("2026-06-25"), method=PaymentMethod.BANK_TRANSFER, reference="SOL-0625-441",         notes="Paid in full",                          created_at=d("2026-06-25")),
    Payment(id="pay_004", firm_id="firm_001", invoice_id="inv_006", client_id="cli_021", amount=5000, currency="USD", payment_date=d("2026-08-08"), method=PaymentMethod.BANK_TRANSFER, reference="CCL-RET-0808",         notes="Retainer replenishment",                created_at=d("2026-08-08")),
]

documents = [
    Document(id="doc_001", firm_id="firm_001", matter_id="mat_001", client_id="cli_014", name="Non-Final Office Action",                   description="Non-final Office Action issued by the USPTO citing prior art under 35 USC 103.",                             type=DocumentType.OFFICE_ACTION,   status=DocumentStatus.FINAL, spid="file_sp_8f31a2c9",  file_name="US2024_0231145_Non_Final_Office_Action.pdf",                    mime_type="application/pdf",                                                                         file_size=2487314,  version=2, uploaded_by="usr_006", tags=["USPTO","office-action","prior-art","response-required"],        created_at=d("2026-06-22"), updated_at=d("2026-06-23")),
    Document(id="doc_002", firm_id="firm_001", matter_id="mat_001", client_id="cli_014", name="Patent Application Specification",          description="Filed specification describing the adaptive neural compression codec and related claims.",                    type=DocumentType.APPLICATION,    status=DocumentStatus.FINAL, spid="file_sp_23b91e77", file_name="Adaptive_Neural_Compression_Codec_Specification.pdf",           mime_type="application/pdf",                                                                         file_size=8945120,  version=3, uploaded_by="usr_005", tags=["application","specification","claims","filed"],                 created_at=d("2024-01-15"), updated_at=d("2026-07-14")),
    Document(id="doc_003", firm_id="firm_001", matter_id="mat_001", client_id="cli_014", name="Response to Office Action - Draft",         description="Attorney draft response addressing cited references and proposed claim amendments.",                          type=DocumentType.RESPONSE,       status=DocumentStatus.DRAFT, spid="file_sp_d71820ac", file_name="OA_Response_Draft_v3.docx",                                     mime_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",                 file_size=183421,   version=3, uploaded_by="usr_001", tags=["draft","office-action","claims","attorney-review"],             created_at=d("2026-08-06"), updated_at=d("2026-08-20")),
    Document(id="doc_004", firm_id="firm_001", matter_id="mat_001", client_id="cli_014", name="Prior Art Reference - Wu et al.",           description="Prior-art publication cited by the examiner in the non-final Office Action.",                                 type=DocumentType.PRIOR_ART,      status=DocumentStatus.FINAL, spid="file_sp_1cc84291", file_name="Wu_Adaptive_Compression_2019.pdf",                              mime_type="application/pdf",                                                                         file_size=3412876,  version=1, uploaded_by="usr_005", tags=["prior-art","examiner-cited","reference"],                         created_at=d("2026-06-24"), updated_at=d("2026-06-24")),
    Document(id="doc_005", firm_id="firm_001", matter_id="mat_002", client_id="cli_009", name="European Patent Grant",                     description="Grant documentation for the European patent covering the battery thermal management assembly.",                type=DocumentType.NOTICE,         status=DocumentStatus.FINAL, spid="file_sp_7a294e61", file_name="EP4273456_B1_Grant_Document.pdf",                               mime_type="application/pdf",                                                                         file_size=1928450,  version=1, uploaded_by="usr_004", tags=["EPO","grant","patent","validated"],                              created_at=d("2026-02-04"), updated_at=d("2026-02-04")),
    Document(id="doc_006", firm_id="firm_001", matter_id="mat_002", client_id="cli_009", name="EPO Renewal Fee Receipt",                   description="Receipt confirming payment of the European patent maintenance fee.",                                          type=DocumentType.FILING_RECEIPT, status=DocumentStatus.FINAL, spid="file_sp_b49f17d2", file_name="EPO_Renewal_Fee_Receipt_2026.pdf",                             mime_type="application/pdf",                                                                         file_size=784221,   version=1, uploaded_by="usr_006", tags=["EPO","renewal","fee","receipt"],                                 created_at=d("2026-01-05"), updated_at=d("2026-01-05")),
    Document(id="doc_007", firm_id="firm_001", matter_id="mat_003", client_id="cli_002", name="Trademark Examination Report",              description="Examination report raising a descriptiveness objection against the DESYN mark.",                              type=DocumentType.OFFICE_ACTION,  status=DocumentStatus.FINAL, spid="file_sp_51bd9d24", file_name="DESYN_Examination_Report.pdf",                                  mime_type="application/pdf",                                                                         file_size=1289450,  version=1, uploaded_by="usr_007", tags=["trademark","examination","section-9","objection"],               created_at=d("2026-05-06"), updated_at=d("2026-05-06")),
    Document(id="doc_008", firm_id="firm_001", matter_id="mat_003", client_id="cli_002", name="Evidence of Acquired Distinctiveness",      description="Marketing and commercial-use evidence collected to support the trademark response.",                           type=DocumentType.EVIDENCE,       status=DocumentStatus.DRAFT, spid="file_sp_9c0ad553", file_name="DESYN_Acquired_Distinctiveness_Evidence.zip",                   mime_type="application/zip",                                                                         file_size=18492732, version=2, uploaded_by="usr_007", tags=["trademark","evidence","distinctiveness","client-materials"],    created_at=d("2026-07-28"), updated_at=d("2026-08-11")),
    Document(id="doc_009", firm_id="firm_001", matter_id="mat_004", client_id="cli_021", name="PCT International Application",            description="Filed PCT application for the distributed ledger certificate verification protocol.",                          type=DocumentType.APPLICATION,    status=DocumentStatus.FINAL, spid="file_sp_4f81a720", file_name="PCT_International_Application_2025.pdf",                       mime_type="application/pdf",                                                                         file_size=11284931, version=2, uploaded_by="usr_001", tags=["PCT","WIPO","blockchain","application"],                        created_at=d("2025-08-20"), updated_at=d("2026-03-12")),
    Document(id="doc_010", firm_id="firm_001", matter_id="mat_004", client_id="cli_021", name="Inventor Declaration",                     description="Signed inventor declaration prepared for the PCT application.",                                                type=DocumentType.CORRESPONDENCE, status=DocumentStatus.FINAL, spid="file_sp_719bd083", file_name="CertChain_Inventor_Declaration.pdf",                            mime_type="application/pdf",                                                                         file_size=628442,   version=1, uploaded_by="usr_005", tags=["inventor","declaration","signed","pct"],                         created_at=d("2026-08-15"), updated_at=d("2026-08-15")),
    Document(id="doc_011", firm_id="firm_001", matter_id="mat_004", client_id="cli_021", name="National Phase Filing Instructions",       description="Client instructions identifying the countries under consideration for national phase entry.",                   type=DocumentType.CORRESPONDENCE, status=DocumentStatus.DRAFT, spid="file_sp_0a62e9fc", file_name="CertChain_National_Phase_Instructions.docx",                    mime_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",                 file_size=226814,   version=1, uploaded_by="usr_005", tags=["national-phase","client-instructions","countries"],              created_at=d("2026-08-17"), updated_at=d("2026-08-17")),
    Document(id="doc_012", firm_id="firm_001", matter_id="mat_005", client_id="cli_006", name="Design Patent Grant",                     description="Issued US design patent documentation for the foldable standing desk frame.",                                   type=DocumentType.NOTICE,         status=DocumentStatus.FINAL, spid="file_sp_c9e44210", file_name="US_D945231_S_Grant.pdf",                                       mime_type="application/pdf",                                                                         file_size=925418,   version=1, uploaded_by="usr_002", tags=["USPTO","design-patent","grant"],                                  created_at=d("2022-01-11"), updated_at=d("2022-01-11")),
    Document(id="doc_013", firm_id="firm_001", matter_id="mat_006", client_id="cli_003", name="Maintenance Fee Abandonment Confirmation", description="Client correspondence confirming that the maintenance fee will not be paid.",                                  type=DocumentType.CORRESPONDENCE, status=DocumentStatus.FINAL, spid="file_sp_4471fe91", file_name="SolTile_Maintenance_Abandonment_Confirmation.pdf",             mime_type="application/pdf",                                                                         file_size=442810,   version=1, uploaded_by="usr_004", tags=["abandonment","client-confirmation","maintenance-fee"],           created_at=d("2026-05-28"), updated_at=d("2026-06-01")),
    Document(id="doc_014", firm_id="firm_001", matter_id="mat_007", client_id="cli_002", name="JPO Notice of Refusal",                   description="Japanese trademark refusal notice citing a potentially conflicting mark.",                                      type=DocumentType.OFFICIAL_LETTER,status=DocumentStatus.FINAL, spid="file_sp_2da71b84", file_name="JPO_SUKOON_Notice_of_Refusal.pdf",                              mime_type="application/pdf",                                                                         file_size=1739845,  version=1, uploaded_by="usr_008", tags=["JPO","trademark","refusal","foreign-counsel"],                  created_at=d("2026-07-10"), updated_at=d("2026-07-10")),
    Document(id="doc_015", firm_id="firm_001", matter_id="mat_007", client_id="cli_002", name="Coexistence Letter - Draft",              description="Draft correspondence proposing coexistence terms with the owner of the cited mark.",                            type=DocumentType.CORRESPONDENCE, status=DocumentStatus.DRAFT, spid="file_sp_5c728e1a", file_name="SUKOON_Coexistence_Letter_Draft.docx",                          mime_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",                 file_size=192442,   version=2, uploaded_by="usr_008", tags=["JPO","coexistence","draft","foreign-counsel"],                  created_at=d("2026-08-01"), updated_at=d("2026-08-18")),
    Document(id="doc_016", firm_id="firm_001", matter_id="mat_008", client_id="cli_030", name="Provisional Patent Specification",        description="Provisional specification covering the real-time LLM hallucination audit trail system.",                        type=DocumentType.APPLICATION,    status=DocumentStatus.FINAL, spid="file_sp_86d9137f", file_name="LLM_Hallucination_Audit_Trail_Provisional.pdf",                 mime_type="application/pdf",                                                                         file_size=6721840,  version=1, uploaded_by="usr_001", tags=["AI","provisional","specification","LLM"],                       created_at=d("2025-02-11"), updated_at=d("2025-02-11")),
]

document_versions = [
    DocumentVersion(id="dv_001", document_id="doc_001", version_number=1, spid="file_sp_8f31a2c9_v1",  file_name="US2024_0231145_Non_Final_Office_Action.pdf",                  mime_type="application/pdf",                                                                         file_size=2478910,  uploaded_by="usr_006", change_note="Initial Office Action uploaded from USPTO correspondence.",                       created_at=d("2026-06-22")),
    DocumentVersion(id="dv_002", document_id="doc_001", version_number=2, spid="file_sp_8f31a2c9_v2",  file_name="US2024_0231145_Non_Final_Office_Action_Annotated.pdf",        mime_type="application/pdf",                                                                         file_size=2487314,  uploaded_by="usr_005", change_note="Added internal annotations and examiner citation references.",               created_at=d("2026-06-23")),
    DocumentVersion(id="dv_003", document_id="doc_002", version_number=1, spid="file_sp_23b91e77_v1",  file_name="Adaptive_Neural_Compression_Codec_Specification.pdf",         mime_type="application/pdf",                                                                         file_size=8421901,  uploaded_by="usr_001", change_note="Original filed specification.",                                             created_at=d("2024-01-15")),
    DocumentVersion(id="dv_004", document_id="doc_002", version_number=2, spid="file_sp_23b91e77_v2",  file_name="Adaptive_Neural_Compression_Codec_Specification_Amended.pdf", mime_type="application/pdf",                                                                         file_size=8784210,  uploaded_by="usr_001", change_note="Updated specification following examiner correspondence.",                   created_at=d("2025-06-11")),
    DocumentVersion(id="dv_005", document_id="doc_002", version_number=3, spid="file_sp_23b91e77_v3",  file_name="Adaptive_Neural_Compression_Codec_Specification_Filed.pdf",   mime_type="application/pdf",                                                                         file_size=8945120,  uploaded_by="usr_005", change_note="Filed version uploaded to matter file.",                                    created_at=d("2026-07-14")),
    DocumentVersion(id="dv_006", document_id="doc_003", version_number=1, spid="file_sp_d71820ac_v1",  file_name="OA_Response_Draft_v1.docx",                                   mime_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",                 file_size=143820,   uploaded_by="usr_001", change_note="Initial response draft prepared.",                                          created_at=d("2026-08-06")),
    DocumentVersion(id="dv_007", document_id="doc_003", version_number=2, spid="file_sp_d71820ac_v2",  file_name="OA_Response_Draft_v2.docx",                                   mime_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",                 file_size=165214,   uploaded_by="usr_001", change_note="Revised claim amendments after attorney review.",                           created_at=d("2026-08-12")),
    DocumentVersion(id="dv_008", document_id="doc_003", version_number=3, spid="file_sp_d71820ac_v3",  file_name="OA_Response_Draft_v3.docx",                                   mime_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",                 file_size=183421,   uploaded_by="usr_001", change_note="Added fallback arguments and updated claim chart.",                        created_at=d("2026-08-20")),
    DocumentVersion(id="dv_009", document_id="doc_008", version_number=1, spid="file_sp_9c0ad553_v1",  file_name="DESYN_Acquired_Distinctiveness_Evidence.zip",                 mime_type="application/zip",                                                                         file_size=15124840, uploaded_by="usr_007", change_note="Initial evidence package from client.",                                      created_at=d("2026-07-28")),
    DocumentVersion(id="dv_010", document_id="doc_008", version_number=2, spid="file_sp_9c0ad553_v2",  file_name="DESYN_Acquired_Distinctiveness_Evidence_Updated.zip",         mime_type="application/zip",                                                                         file_size=18492732, uploaded_by="usr_007", change_note="Added additional marketing materials and invoices.",                         created_at=d("2026-08-11")),
    DocumentVersion(id="dv_011", document_id="doc_009", version_number=1, spid="file_sp_4f81a720_v1",  file_name="PCT_International_Application_2025.pdf",                      mime_type="application/pdf",                                                                         file_size=10831421, uploaded_by="usr_001", change_note="Initial PCT filing package.",                                                created_at=d("2025-08-20")),
    DocumentVersion(id="dv_012", document_id="doc_009", version_number=2, spid="file_sp_4f81a720_v2",  file_name="PCT_International_Application_2025_Filed.pdf",                mime_type="application/pdf",                                                                         file_size=11284931, uploaded_by="usr_001", change_note="Final filed copy uploaded after WIPO filing.",                               created_at=d("2026-03-12")),
    DocumentVersion(id="dv_013", document_id="doc_011", version_number=1, spid="file_sp_0a62e9fc_v1",  file_name="CertChain_National_Phase_Instructions.docx",                  mime_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",                 file_size=198442,   uploaded_by="usr_005", change_note="Initial country selection instructions.",                                  created_at=d("2026-08-17")),
    DocumentVersion(id="dv_014", document_id="doc_015", version_number=1, spid="file_sp_5c728e1a_v1",  file_name="SUKOON_Coexistence_Letter_Draft_v1.docx",                     mime_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",                 file_size=162310,   uploaded_by="usr_008", change_note="Initial coexistence proposal drafted by Japanese counsel.",              created_at=d("2026-08-01")),
    DocumentVersion(id="dv_015", document_id="doc_015", version_number=2, spid="file_sp_5c728e1a_v2",  file_name="SUKOON_Coexistence_Letter_Draft_v2.docx",                     mime_type="application/vnd.openxmlformats-officedocument.wordprocessingml.document",                 file_size=192442,   uploaded_by="usr_008", change_note="Updated proposed coexistence terms following client comments.",          created_at=d("2026-08-18")),
    DocumentVersion(id="dv_016", document_id="doc_016", version_number=1, spid="file_sp_86d9137f_v1",  file_name="LLM_Hallucination_Audit_Trail_Provisional.pdf",               mime_type="application/pdf",                                                                         file_size=6721840,  uploaded_by="usr_001", change_note="Original provisional specification.",                                        created_at=d("2025-02-11")),
]


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def seed():
    print("Creating tables...")
    create_db_and_tables()

    with Session(engine) as session:
        print("Seeding firm...")
        session.add(firm)
        session.commit()

        print("Seeding users...")
        session.add_all(users)
        session.commit()

        print("Seeding clients...")
        session.add_all(clients)
        session.commit()

        print("Seeding matters...")
        session.add_all(matters)
        session.commit()

        print("Seeding matter assignments...")
        session.add_all(matter_assignments)
        session.commit()

        print("Seeding deadlines...")
        session.add_all(deadlines)
        session.commit()

        print("Seeding billing rates...")
        session.add_all(billing_rates)
        session.commit()

        print("Seeding billing arrangements...")
        session.add_all(billing_arrangements)
        session.commit()

        # Invoices before time_entries/expenses (FK invoice_id)
        print("Seeding invoices...")
        session.add_all(invoices)
        session.commit()

        print("Seeding time entries...")
        session.add_all(time_entries)
        session.commit()

        print("Seeding expenses...")
        session.add_all(expenses)
        session.commit()

        print("Seeding invoice line items...")
        session.add_all(invoice_line_items)
        session.commit()

        print("Seeding payments...")
        session.add_all(payments)
        session.commit()

        print("Seeding documents...")
        session.add_all(documents)
        session.commit()

        print("Seeding document versions...")
        session.add_all(document_versions)
        session.commit()

    print("\n✅  Database seeded successfully.")


if __name__ == "__main__":
    seed()
