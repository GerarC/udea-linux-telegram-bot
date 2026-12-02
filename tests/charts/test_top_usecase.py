from datetime import date

import charts.domain.usecase.top_usecase as top_usecase_module
from charts.domain.model.ranked_user import RankedUser
from charts.domain.model.top_scope import TopScope
from charts.domain.usecase.top_usecase import TopUsecase
from tests.charts.fakes import FakeChartDataPort


def _user(user_id: int, message_count: int) -> RankedUser:
    return RankedUser(user_id=user_id, username=f"user{user_id}", full_name="", message_count=message_count)


async def test_queries_both_rankings_by_default(monkeypatch):
    monkeypatch.setattr(top_usecase_module, "current_month", lambda zone: date(2026, 12, 1))
    monthly = [_user(2, 40), _user(1, 30)]
    all_time = [_user(1, 900), _user(2, 800)]
    port = FakeChartDataPort(monthly_ranking=monthly, all_time_ranking=all_time)
    usecase = TopUsecase(chart_data_port=port, top_limit=2)

    ranking = await usecase.get_top(chat_id=1)

    assert ranking.scope is TopScope.BOTH
    assert ranking.period_month == date(2026, 12, 1)
    assert ranking.monthly == tuple(monthly)
    assert ranking.all_time == tuple(all_time)
    assert ("monthly_ranking", 1, date(2026, 12, 1), 2) in port.calls
    assert ("all_time_ranking", 1, 2) in port.calls


async def test_month_scope_only_queries_the_monthly_ranking(monkeypatch):
    monkeypatch.setattr(top_usecase_module, "current_month", lambda zone: date(2026, 12, 1))
    port = FakeChartDataPort(monthly_ranking=[_user(1, 10)], all_time_ranking=[_user(1, 100)])
    usecase = TopUsecase(chart_data_port=port)

    ranking = await usecase.get_top(chat_id=1, scope=TopScope.MONTH)

    assert ranking.monthly == (_user(1, 10),)
    assert ranking.all_time == ()
    assert port.calls == [("monthly_ranking", 1, date(2026, 12, 1), 10)]


async def test_all_time_scope_only_queries_the_all_time_ranking(monkeypatch):
    monkeypatch.setattr(top_usecase_module, "current_month", lambda zone: date(2026, 12, 1))
    port = FakeChartDataPort(monthly_ranking=[_user(1, 10)], all_time_ranking=[_user(1, 100)])
    usecase = TopUsecase(chart_data_port=port)

    ranking = await usecase.get_top(chat_id=1, scope=TopScope.ALL_TIME)

    assert ranking.monthly == ()
    assert ranking.all_time == (_user(1, 100),)
    assert port.calls == [("all_time_ranking", 1, 10)]


async def test_empty_chat_returns_empty_panels(monkeypatch):
    monkeypatch.setattr(top_usecase_module, "current_month", lambda zone: date(2026, 12, 1))
    usecase = TopUsecase(chart_data_port=FakeChartDataPort())

    ranking = await usecase.get_top(chat_id=1)

    assert ranking.monthly == ()
    assert ranking.all_time == ()
