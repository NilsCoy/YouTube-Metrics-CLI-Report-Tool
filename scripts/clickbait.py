import pandas as pd

class ClickbaitReport:
    """
    Отчет для выявления кликбейтных видео.

    Кликбейтными считаются видео с:
    - ctr > 15
    - retention_rate < 40
    """
    def __init__(self, df):
        """
        Инициализирует отчет.

        :param df: pandas DataFrame с колонками
                   title, ctr, retention_rate
        """
        self.df = df

    def generate(self):
        """
        Формирует отчет.

        Фильтрует данные по условиям кликбейта и сортирует
        результат по убыванию ctr.

        :return: pandas DataFrame с отфильтрованными данными
        """
        result = self.df[
            (self.df["ctr"] > 15) &
            (self.df["retention_rate"] < 40)
        ].sort_values(by="ctr", ascending=False)

        return result