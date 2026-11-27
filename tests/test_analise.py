from unittest import TestCase

import pandas as pd

from src.analise import clean_data, pix_by_month


class TestAnalysis(TestCase):
    def test_clean_data_drops_infinite_values(self) -> None:
        df = pd.DataFrame({
            'transacao_id': [1, 2, 3],
            'data': '2025-01-01',
            'valor': ['inf', '-inf', '10'],
            'categoria': 'Compras',
        })

        self.assertEqual(clean_data(df)['transacao_id'].tolist(), [3])

    def test_clean_data_drops_blank_category(self) -> None:
        df = pd.DataFrame({
            'transacao_id': [1, 2],
            'data': '2025-01-01',
            'valor': 10,
            'categoria': [' \t ', ' compras '],
        })

        self.assertEqual(clean_data(df)['categoria'].tolist(), ['Compras'])

    def test_pix_by_month_ignores_case_and_surrounding_spaces(self) -> None:
        df = pd.DataFrame({
            'mes': '2025-01',
            'tipo': ['Pix', '  pIX\t', 'crédito', None],
        })

        self.assertEqual(pix_by_month(df).to_dict(), {'2025-01': 50.0})
