import pandas as pd
from scripts.clickbait import ClickbaitReport

def test_clickbait_filtering():
    """
    Проверяет, что остаются только видео с ctr > 15
    и retention_rate < 40.
    """
    data = pd.DataFrame([
        {"title": "A", "ctr": 20, "retention_rate": 30},
        {"title": "B", "ctr": 10, "retention_rate": 30},
        {"title": "C", "ctr": 20, "retention_rate": 50},
    ])

    report = ClickbaitReport(data)
    result = report.generate()

    assert len(result) == 1
    assert result.iloc[0]["title"] == "A"

def test_sorting():
    """
    Проверяет, что результат отсортирован по убыванию ctr.
    """
    data = pd.DataFrame([
        {"title": "A", "ctr": 18, "retention_rate": 30},
        {"title": "B", "ctr": 25, "retention_rate": 30},
    ])

    report = ClickbaitReport(data)
    result = report.generate()

    assert result.iloc[0]["title"] == "B"