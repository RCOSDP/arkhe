"""Clear the shoulder pin on principals above the organisation

Revision ID: c1f8e63a2d47
Revises: b9d4a17c3e85
Create Date: 2026-12-15

A pin narrows an organisation's reach to one of its shoulders, so it is defined only for
authority=manager. Registration used to accept a shoulder_id with authority=naan or
system as well, and the reach checks never looked at it there: such a principal reached
every shoulder under the NAAN while the ledger listed it as pinned (Issue #19).
Registration now refuses the combination.

Rows already registered that way have their shoulder_id cleared. Their reach does not
change, since the pin was never applied; only the label that claimed otherwise goes. The
other way out, lowering them to authority=manager, would have stopped keys in use without
warning, and which one the person registering meant cannot be read from the row.
"""

from collections.abc import Sequence

from alembic import op

revision: str = "c1f8e63a2d47"
down_revision: str | Sequence[str] | None = "b9d4a17c3e85"
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    op.execute(
        "UPDATE client SET shoulder_id = NULL "
        "WHERE authority <> 'manager' AND shoulder_id IS NOT NULL"
    )


def downgrade() -> None:
    # Nothing to put back: which shoulder each row named is not kept, and the value had
    # no effect on reach while it was there.
    pass
