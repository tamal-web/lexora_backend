"""
SQLModel models converted from schemas.ts

Notes on conversions / small fixes made along the way:
- All ids are UUID strings generated via gen_uuid(), matching the example pattern.
- camelCase TS fields -> snake_case Python/DB columns (SQLModel/Postgres convention).
- List[str] fields (Matter.tags/classes, Document.tags) are stored as JSON columns.
- A few original typos were corrected: `filling_date` -> `filing_date`,
  `priorty` -> `priority`, `fee_ammount` -> `fee_amount`, `fee_curency` -> `fee_currency`.
- The `MatterAssignment` junction table's denormalized `userName` is kept as `user_name`.
- FeeStatus's "N/A" value is exposed as the enum member `NA` (Python identifiers can't
  contain a slash) while the underlying stored string is still "N/A".
"""

import uuid
from datetime import datetime
from enum import Enum
from typing import List, Optional

from sqlalchemy import JSON, Column
from sqlmodel import Field, Relationship, SQLModel


def gen_uuid() -> str:
    return str(uuid.uuid4())


# ---------------------------------------------------------------------------
# Enums
# ---------------------------------------------------------------------------


class FirmRole(str, Enum):
    RESPONSIBLE_ATTORNEY = "RESPONSIBLE_ATTORNEY"
    BILLING_ATTORNEY = "BILLING_ATTORNEY"
    ORIGINATING_ATTORNEY = "ORIGINATING_ATTORNEY"
    SUPERVISING_ATTORNEY = "SUPERVISING_ATTORNEY"
    PARALEGAL = "PARALEGAL"
    DOCKETING_CLERK = "DOCKETING_CLERK"
    CASE_MANAGER = "CASE_MANAGER"
    FOREIGN_ASSOCIATE = "FOREIGN_ASSOCIATE"


class MatterType(str, Enum):
    PATENT_UTILITY = "PATENT_UTILITY"
    PATENT_DESIGN = "PATENT_DESIGN"
    PATENT_PROVISIONAL = "PATENT_PROVISIONAL"
    PATENT_PCT = "PATENT_PCT"
    PATENT_NATIONAL_PHASE = "PATENT_NATIONAL_PHASE"
    TRADEMARK_APPLICATION = "TRADEMARK_APPLICATION"
    TRADEMARK_OPPOSITION = "TRADEMARK_OPPOSITION"
    TRADEMARK_RENEWAL = "TRADEMARK_RENEWAL"
    COPYRIGHT_REGISTRATION = "COPYRIGHT_REGISTRATION"
    IP_LITIGATION = "IP_LITIGATION"
    CIVIL_LITIGATION = "CIVIL_LITIGATION"
    LICENSING_TRANSACTIONAL = "LICENSING_TRANSACTIONAL"
    TRADE_SECRET = "TRADE_SECRET"
    PORTFOLIO_MANAGEMENT = "PORTFOLIO_MANAGEMENT"
    CLIENT_COUNSELING = "CLIENT_COUNSELING"
    OTHER = "OTHER"


class MatterStatus(str, Enum):
    OPEN = "OPEN"
    PENDING = "PENDING"
    ON_HOLD = "ON_HOLD"
    ABANDONED = "ABANDONED"
    CLOSED = "CLOSED"
    ARCHIVED = "ARCHIVED"


class DeadlineType(str, Enum):
    STATUTORY_BAR_DATE = "STATUTORY_BAR_DATE"
    OFFICE_ACTION_RESPONSE = "OFFICE_ACTION_RESPONSE"
    RENEWAL_MAINTENANCE_FEE = "RENEWAL_MAINTENANCE_FEE"
    PRIORITY_DEADLINE = "PRIORITY_DEADLINE"
    FILING_DEADLINE = "FILING_DEADLINE"
    DISCOVERY_DEADLINE = "DISCOVERY_DEADLINE"
    COURT_HEARING = "COURT_HEARING"
    COURT_FILING = "COURT_FILING"
    CLIENT_REPORTING = "CLIENT_REPORTING"
    INTERNAL_REVIEW = "INTERNAL_REVIEW"


class DeadlineStatus(str, Enum):
    DOCKETED = "DOCKETED"
    UPCOMING = "UPCOMING"
    DUE_SOON = "DUE_SOON"
    OVERDUE = "OVERDUE"
    COMPLETED = "COMPLETED"
    EXTENDED = "EXTENDED"
    WAIVED = "WAIVED"


class DeadlinePriority(str, Enum):
    CRITICAL = "CRITICAL"
    STANDARD = "STANDARD"
    SOFT = "SOFT"


class FeeStatus(str, Enum):
    NA = "N/A"
    UNPAID = "UNPAID"
    PAID = "PAID"
    WAIVED = "WAIVED"


class TimeEntryStatus(str, Enum):
    DRAFT = "DRAFT"
    UNBILLED = "UNBILLED"
    BILLED = "BILLED"
    NON_BILLABLE = "NON_BILLABLE"


class InvoiceStatus(str, Enum):
    DRAFT = "DRAFT"
    SENT = "SENT"
    PARTIALLY_PAID = "PARTIALLY_PAID"
    PAID = "PAID"
    OVERDUE = "OVERDUE"
    VOID = "VOID"


class LineItemType(str, Enum):
    TIME = "TIME"
    EXPENSE = "EXPENSE"
    FEE = "FEE"
    FLAT_FEE = "FLAT_FEE"
    OTHER = "OTHER"


class PaymentMethod(str, Enum):
    CHECK = "CHECK"
    BANK_TRANSFER = "BANK_TRANSFER"
    CARD = "CARD"
    CASH = "CASH"
    OTHER = "OTHER"


class BillingMethod(str, Enum):
    HOURLY = "HOURLY"
    FLAT_FEE = "FLAT_FEE"
    RETAINER = "RETAINER"
    CONTINGENCY = "CONTINGENCY"
    CAPPED = "CAPPED"
    BLENDED = "BLENDED"


class BillingFrequency(str, Enum):
    MONTHLY = "MONTHLY"
    QUARTERLY = "QUARTERLY"
    ON_DEMAND = "ON_DEMAND"


class DocumentStatus(str, Enum):
    DRAFT = "DRAFT"
    FINAL = "FINAL"
    ARCHIVED = "ARCHIVED"


class DocumentType(str, Enum):
    OFFICE_ACTION = "OFFICE_ACTION"
    APPLICATION = "APPLICATION"
    RESPONSE = "RESPONSE"
    AMENDMENT = "AMENDMENT"
    FILING_RECEIPT = "FILING_RECEIPT"
    NOTICE = "NOTICE"
    ASSIGNMENT = "ASSIGNMENT"
    PRIORITY_DOCUMENT = "PRIORITY_DOCUMENT"
    PRIOR_ART = "PRIOR_ART"
    SEARCH_REPORT = "SEARCH_REPORT"
    OFFICIAL_LETTER = "OFFICIAL_LETTER"
    COURT_FILING = "COURT_FILING"
    COURT_ORDER = "COURT_ORDER"
    CONTRACT = "CONTRACT"
    AGREEMENT = "AGREEMENT"
    CORRESPONDENCE = "CORRESPONDENCE"
    INVOICE = "INVOICE"
    RECEIPT = "RECEIPT"
    EVIDENCE = "EVIDENCE"
    OTHER = "OTHER"


# ---------------------------------------------------------------------------
# Core firm / people models
# ---------------------------------------------------------------------------


class Firm(SQLModel, table=True):
    __tablename__ = "firm"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    name: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    users: List["User"] = Relationship(back_populates="firm")
    clients: List["Client"] = Relationship(back_populates="firm")
    matters: List["Matter"] = Relationship(back_populates="firm")


class User(SQLModel, table=True):
    __tablename__ = "user"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    firm_id: str = Field(foreign_key="firm.id")
    name: str
    email: str
    title: str
    is_active: bool = Field(default=True)

    firm: Optional[Firm] = Relationship(back_populates="users")
    assignments: List["MatterAssignment"] = Relationship(back_populates="user")


class Client(SQLModel, table=True):
    __tablename__ = "client"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    firm_id: str = Field(foreign_key="firm.id")
    name: str
    primary_contact_name: str
    primary_contact_email: str
    primary_contact_phone: str

    firm: Optional[Firm] = Relationship(back_populates="clients")
    matters: List["Matter"] = Relationship(back_populates="client")


# ---------------------------------------------------------------------------
# Matter + assignments
# ---------------------------------------------------------------------------


# Junction table linking a Matter to the Users working on it.
# One matter can have many assignments (one per user per role); one user
# can be assigned to many matters. Replaces the old Matter.responsible_attorney /
# billing_attorney / paralegal string fields.
class MatterAssignment(SQLModel, table=True):
    __tablename__ = "matter_assignment"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    matter_id: str = Field(foreign_key="matter.id")
    user_id: str = Field(foreign_key="user.id")
    user_name: str  # denormalized for easy display
    role: FirmRole
    created_at: datetime = Field(default_factory=datetime.utcnow)

    matter: Optional["Matter"] = Relationship(back_populates="assignments")
    user: Optional[User] = Relationship(back_populates="assignments")


class Matter(SQLModel, table=True):
    __tablename__ = "matter"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    firm_id: str = Field(foreign_key="firm.id")
    matter_number: str
    title: str
    desc: Optional[str] = Field(default=None)
    type: MatterType
    status: MatterStatus = Field(default=MatterStatus.OPEN)
    client_id: Optional[str] = Field(default=None, foreign_key="client.id")
    # responsible_attorney / billing_attorney / paralegal removed —
    # resolve via MatterAssignment[] where matter_id == this.id
    priority_date: Optional[datetime] = Field(default=None)
    filing_date: Optional[datetime] = Field(default=None)
    publication_date: Optional[datetime] = Field(default=None)
    grant_date: Optional[datetime] = Field(default=None)
    expiry_date: Optional[datetime] = Field(default=None)
    abandonment_date: Optional[datetime] = Field(default=None)
    country: str
    jurisdiction: Optional[str] = Field(default=None)
    art_unit: Optional[str] = Field(default=None)
    examiner: Optional[str] = Field(default=None)
    application_number: Optional[str] = Field(default=None)
    publication_number: Optional[str] = Field(default=None)
    patent_number: Optional[str] = Field(default=None)
    registration_number: Optional[str] = Field(default=None)
    classes: Optional[List[str]] = Field(default=None, sa_column=Column(JSON))
    tags: Optional[List[str]] = Field(default=None, sa_column=Column(JSON))
    estimated_value: Optional[float] = Field(default=None)
    billing_code: Optional[str] = Field(default=None)
    is_archived: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    firm: Optional[Firm] = Relationship(back_populates="matters")
    client: Optional[Client] = Relationship(back_populates="matters")
    assignments: List[MatterAssignment] = Relationship(back_populates="matter")
    deadlines: List["Deadline"] = Relationship(back_populates="matter")
    documents: List["Document"] = Relationship(back_populates="matter")
    billing_arrangement: Optional["BillingArrangement"] = Relationship(
        back_populates="matter"
    )


class Deadline(SQLModel, table=True):
    __tablename__ = "deadline"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    matter_id: str = Field(foreign_key="matter.id")
    title: str
    description: Optional[str] = Field(default=None)
    action_type: DeadlineType
    status: DeadlineStatus = Field(default=DeadlineStatus.UPCOMING)
    priority: DeadlinePriority = Field(default=DeadlinePriority.STANDARD)
    due_date: datetime
    reminder_date: Optional[datetime] = Field(default=None)
    second_reminder_date: Optional[datetime] = Field(default=None)
    assigned_to: Optional[str] = Field(default=None, foreign_key="user.id")  # User.id
    completed_by: Optional[str] = Field(default=None, foreign_key="user.id")  # User.id
    notes: Optional[str] = Field(default=None)
    is_court_deadline: bool = Field(default=False)
    fee_amount: Optional[float] = Field(default=None)
    fee_currency: Optional[str] = Field(default=None)
    fee_status: FeeStatus = Field(default=FeeStatus.NA)
    fee_paid_date: Optional[datetime] = Field(default=None)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    matter: Optional[Matter] = Relationship(back_populates="deadlines")


# ---------------------------------------------------------------------------
# Billing
# ---------------------------------------------------------------------------


class BillingRate(SQLModel, table=True):
    __tablename__ = "billing_rate"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    firm_id: str = Field(foreign_key="firm.id")
    user_id: Optional[str] = Field(default=None, foreign_key="user.id")
    client_id: Optional[str] = Field(default=None, foreign_key="client.id")
    matter_id: Optional[str] = Field(default=None, foreign_key="matter.id")

    hourly_rate: float
    currency: str

    effective_from: datetime
    effective_to: Optional[datetime] = Field(default=None)

    created_at: datetime = Field(default_factory=datetime.utcnow)


class TimeEntry(SQLModel, table=True):
    __tablename__ = "time_entry"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    firm_id: str = Field(foreign_key="firm.id")

    matter_id: str = Field(foreign_key="matter.id")
    user_id: str = Field(foreign_key="user.id")

    date: datetime

    hours: float
    rate: float
    amount: float

    description: str

    status: TimeEntryStatus = Field(default=TimeEntryStatus.DRAFT)

    invoice_id: Optional[str] = Field(default=None, foreign_key="invoice.id")

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    invoice: Optional["Invoice"] = Relationship(back_populates="time_entries")


class Expense(SQLModel, table=True):
    __tablename__ = "expense"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    firm_id: str = Field(foreign_key="firm.id")

    matter_id: str = Field(foreign_key="matter.id")
    user_id: Optional[str] = Field(default=None, foreign_key="user.id")

    date: datetime
    description: str

    category: str

    amount: float
    currency: str

    is_billable: bool = Field(default=True)

    invoice_id: Optional[str] = Field(default=None, foreign_key="invoice.id")

    receipt_url: Optional[str] = Field(default=None)

    created_at: datetime = Field(default_factory=datetime.utcnow)

    invoice: Optional["Invoice"] = Relationship(back_populates="expenses")


class Invoice(SQLModel, table=True):
    __tablename__ = "invoice"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    firm_id: str = Field(foreign_key="firm.id")

    client_id: str = Field(foreign_key="client.id")

    invoice_number: str

    issue_date: datetime
    due_date: datetime

    subtotal: float
    tax: float
    discount: float
    total: float

    amount_paid: float
    balance_due: float

    status: InvoiceStatus = Field(default=InvoiceStatus.DRAFT)

    notes: Optional[str] = Field(default=None)

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    line_items: List["InvoiceLineItem"] = Relationship(back_populates="invoice")
    payments: List["Payment"] = Relationship(back_populates="invoice")
    time_entries: List[TimeEntry] = Relationship(back_populates="invoice")
    expenses: List[Expense] = Relationship(back_populates="invoice")


class InvoiceLineItem(SQLModel, table=True):
    __tablename__ = "invoice_line_item"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    invoice_id: str = Field(foreign_key="invoice.id")

    matter_id: Optional[str] = Field(default=None, foreign_key="matter.id")

    description: str

    quantity: float
    unit_price: float
    amount: float

    type: LineItemType

    time_entry_id: Optional[str] = Field(default=None, foreign_key="time_entry.id")
    expense_id: Optional[str] = Field(default=None, foreign_key="expense.id")

    invoice: Optional[Invoice] = Relationship(back_populates="line_items")


class Payment(SQLModel, table=True):
    __tablename__ = "payment"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    firm_id: str = Field(foreign_key="firm.id")

    invoice_id: str = Field(foreign_key="invoice.id")
    client_id: str = Field(foreign_key="client.id")

    amount: float
    currency: str

    payment_date: datetime

    method: PaymentMethod

    reference: Optional[str] = Field(default=None)

    notes: Optional[str] = Field(default=None)

    created_at: datetime = Field(default_factory=datetime.utcnow)

    invoice: Optional[Invoice] = Relationship(back_populates="payments")


class BillingArrangement(SQLModel, table=True):
    __tablename__ = "billing_arrangement"

    id: str = Field(default_factory=gen_uuid, primary_key=True)
    matter_id: str = Field(foreign_key="matter.id")

    method: BillingMethod

    currency: str

    flat_fee: Optional[float] = Field(default=None)
    hourly_rate: Optional[float] = Field(default=None)
    retainer_amount: Optional[float] = Field(default=None)
    billing_cap: Optional[float] = Field(default=None)

    billing_frequency: BillingFrequency

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    matter: Optional[Matter] = Relationship(back_populates="billing_arrangement")


# ---------------------------------------------------------------------------
# Documents
# ---------------------------------------------------------------------------


class Document(SQLModel, table=True):
    __tablename__ = "document"

    id: str = Field(default_factory=gen_uuid, primary_key=True)

    firm_id: str = Field(foreign_key="firm.id")

    matter_id: Optional[str] = Field(default=None, foreign_key="matter.id")
    client_id: Optional[str] = Field(default=None, foreign_key="client.id")

    name: str
    description: Optional[str] = Field(default=None)

    type: DocumentType
    status: DocumentStatus = Field(default=DocumentStatus.DRAFT)

    spid: str  # ID of the file in the document storage service provider

    file_name: str
    mime_type: str
    file_size: int

    version: int = Field(default=1)

    uploaded_by: str = Field(foreign_key="user.id")  # User.id

    tags: Optional[List[str]] = Field(default=None, sa_column=Column(JSON))

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    matter: Optional[Matter] = Relationship(back_populates="documents")
    versions: List["DocumentVersion"] = Relationship(back_populates="document")


class DocumentVersion(SQLModel, table=True):
    __tablename__ = "document_version"

    id: str = Field(default_factory=gen_uuid, primary_key=True)

    document_id: str = Field(foreign_key="document.id")

    version_number: int

    spid: str  # ID of this version's file in the storage provider

    file_name: str
    mime_type: str
    file_size: int

    uploaded_by: str = Field(foreign_key="user.id")

    change_note: Optional[str] = Field(default=None)

    created_at: datetime = Field(default_factory=datetime.utcnow)

    document: Optional[Document] = Relationship(back_populates="versions")
