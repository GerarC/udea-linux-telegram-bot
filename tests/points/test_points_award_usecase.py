from points.domain.usecase.points_award_usecase import PointsAwardUsecase
from tests.points.fakes import FakePointsRepository


async def test_award_points_accumulates_and_returns_new_total():
    repo = FakePointsRepository()
    usecase = PointsAwardUsecase(repository_port=repo)

    assert await usecase.award_points(1, 42, "fulano", "Fulano", 5) == 5
    assert await usecase.award_points(1, 42, "fulano", "Fulano", 3) == 8
