"""Clear the shoulder pin and the organisation on principals above the organisation

Revision ID: c1f8e63a2d47
Revises: b9d4a17c3e85
Create Date: 2026-12-15

A pin narrows an organisation's reach to one of its shoulders, so it is defined only for
authority=manager. Registration used to accept a shoulder_id with authority=naan or
system as well, and the reach checks never looked at it there: such a principal reached
every shoulder under the NAAN while the ledger listed it as pinned (Issue #19).
Registration now refuses the combination.

Registration filled in manager_id from that shoulder, and a NAAN-wide principal could
also be registered with a manager_id directly. That was worse than a wrong label: an
organisation's administrator manages the principals carrying its manager_id, so it
could issue a NAAN-wide key, and the principal was counted against that organisation's
quota and stopped when it departed. Registration now refuses both, and the
administrative operations compare tiers as well (admin_ops.client_in_reach).

Rows already registered that way have both cleared. Their reach does not change, since
neither value ever narrowed it; what goes is the label that claimed otherwise, and the
organisation's hold on them. The other way out, lowering them to authority=manager,
would have stopped keys in use without warning, and which one the person registering
meant cannot be read from the row.
"""

from collections.abc import Sequence

from alembic import op

revision: str = "c1f8e63a2d47"
down_revision: str | Sequence[str] | None = "b9d4a17c3e85"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.execute(
        "UPDATE client SET shoulder_id = NULL, manager_id = NULL "
        "WHERE authority <> 'manager' "
        "AND (shoulder_id IS NOT NULL OR manager_id IS NOT NULL)"
    )


def downgrade() -> None:
    # Nothing to put back: which shoulder and organisation each row named is not kept,
    # and neither widened its reach while it was there.
    pass
