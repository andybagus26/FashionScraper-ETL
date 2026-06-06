import unittest
import pandas as pd
from unittest.mock import patch, MagicMock
import os
from utils.load import load_to_csv, load_to_gsheets, load_to_postgresql

class TestLoad(unittest.TestCase):

    def get_sample_df(self):
        """DataFrame sample untuk testing"""
        return pd.DataFrame({
            'Title': ['T-shirt 1', 'Hoodie 2'],
            'Price': [160000.0, 320000.0],
            'Rating': [4.5, 3.8],
            'Colors': [3, 2],
            'Size': ['M', 'L'],
            'Gender': ['Men', 'Women'],
            'Timestamp': ['2026-01-01T00:00:00', '2026-01-01T00:00:00']
        })
    def test_load_csv_berhasil(self):
        """Test penyimpanan ke CSV berhasil"""
        df = self.get_sample_df()
        result = load_to_csv(df, output_filename="test_output.csv")
        self.assertTrue(result)
        self.assertTrue(os.path.exists("test_output.csv"))
        os.remove("test_output.csv")

    def test_load_csv_dataframe_kosong(self):
        """Test load CSV dengan DataFrame kosong mengembalikan False"""
        result = load_to_csv(pd.DataFrame(), output_filename="test_output.csv")
        self.assertFalse(result)

    def test_load_csv_none(self):
        """Test load CSV dengan None mengembalikan False"""
        result = load_to_csv(None, output_filename="test_output.csv")
        self.assertFalse(result)

    def test_load_csv_isi_benar(self):
        """Test isi file CSV sesuai dengan DataFrame"""
        df = self.get_sample_df()
        load_to_csv(df, output_filename="test_output.csv")
        loaded = pd.read_csv("test_output.csv")
        self.assertEqual(len(loaded), 2)
        self.assertListEqual(list(loaded.columns), list(df.columns))
        os.remove("test_output.csv")

    @patch('utils.load.gspread.authorize')
    @patch('utils.load.ServiceAccountCredentials.from_json_keyfile_name')
    def test_load_gsheets_berhasil(self, mock_creds, mock_auth):
        """Test penyimpanan ke Google Sheets berhasil"""
        mock_worksheet = MagicMock()
        mock_spreadsheet = MagicMock()
        mock_spreadsheet.sheet1 = mock_worksheet
        mock_auth.return_value.open_by_key.return_value = mock_spreadsheet

        df = self.get_sample_df()
        result = load_to_gsheets(df, spreadsheet_id="test_id")
        self.assertTrue(result)

    @patch('utils.load.gspread.authorize')
    @patch('utils.load.ServiceAccountCredentials.from_json_keyfile_name')
    def test_load_gsheets_dataframe_kosong(self, mock_creds, mock_auth):
        """Test load Google Sheets dengan DataFrame kosong"""
        result = load_to_gsheets(pd.DataFrame(), spreadsheet_id="test_id")
        self.assertFalse(result)

    def test_load_gsheets_credentials_tidak_ada(self):
        """Test load Google Sheets jika file credentials tidak ditemukan"""
        df = self.get_sample_df()
        result = load_to_gsheets(df, spreadsheet_id="test_id", credentials_file="tidak_ada.json")
        self.assertFalse(result)

    @patch('utils.load.create_engine')
    def test_load_postgresql_berhasil(self, mock_engine):
        """Test penyimpanan ke PostgreSQL berhasil"""
        mock_engine.return_value = MagicMock()
        df = self.get_sample_df()
        with patch.object(df, 'to_sql', return_value=None):
            result = load_to_postgresql(df, db_url="postgresql://localhost/test")
        self.assertTrue(result)

    @patch('utils.load.create_engine')
    def test_load_postgresql_dataframe_kosong(self, mock_engine):
        """Test load PostgreSQL dengan DataFrame kosong"""
        result = load_to_postgresql(pd.DataFrame(), db_url="postgresql://localhost/test")
        self.assertFalse(result)

    @patch('utils.load.create_engine')
    def test_load_postgresql_none(self, mock_engine):
        """Test load PostgreSQL dengan None"""
        result = load_to_postgresql(None, db_url="postgresql://localhost/test")
        self.assertFalse(result)

    @patch('utils.load.create_engine')
    def test_load_postgresql_error(self, mock_engine):
        """Test load PostgreSQL menangani error dengan baik"""
        mock_engine.side_effect = Exception("Connection failed")
        df = self.get_sample_df()
        result = load_to_postgresql(df, db_url="postgresql://localhost/test")
        self.assertFalse(result)

if __name__ == '__main__':
    unittest.main()