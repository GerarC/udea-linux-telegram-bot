from dataclasses import dataclass
from datetime import date

from charts.domain.model.ranked_user import RankedUser
from charts.domain.model.top_scope import TopScope


@dataclass(frozen=True)
class TopRanking:
    scope: TopScope
    period_month: date
    monthly: tuple[RankedUser, ...]
    all_time: tuple[RankedUser, ...]
