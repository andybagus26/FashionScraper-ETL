import unittest
from unittest.mock import patch, MagicMock
from utils.extract import extract_data

class TestExtract(unittest.TestCase):

    @patch('utils.extract.requests.get')
    def test_extract_berhasil(self, mock_get):
        """Test ekstraksi berhasil mengambil data dari halaman"""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = '''
        <html>
          <div class="collection-card">
            <h3 class="product-title">T-shirt 1</h3>
            <span class="price">$10.00</span>
            <p>⭐ 4.5 / 5</p>
            <p>3 Colors</p>
            <p>Size: M</p>
            <p>Gender: Men</p>
          </div>
        </html>
        '''
        mock_get.return_value = mock_response

        result = extract_data("https://fashion-studio.dicoding.dev", total_pages=1)

        self.assertIsNotNone(result)
        self.assertIsInstance(result, list)
        self.assertGreater(len(result), 0)

    @patch('utils.extract.requests.get')
    def test_extract_struktur_data(self, mock_get):
        """Test struktur data hasil ekstraksi memiliki semua kolom"""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = '''
        <html>
          <div class="collection-card">
            <h3 class="product-title">T-shirt 1</h3>
            <span class="price">$10.00</span>
            <p>⭐ 4.5 / 5</p>
            <p>3 Colors</p>
            <p>Size: M</p>
            <p>Gender: Men</p>
          </div>
        </html>
        '''
        mock_get.return_value = mock_response

        result = extract_data("https://fashion-studio.dicoding.dev", total_pages=1)

        self.assertIn('Title', result[0])
        self.assertIn('Price', result[0])
        self.assertIn('Rating', result[0])
        self.assertIn('Colors', result[0])
        self.assertIn('Size', result[0])
        self.assertIn('Gender', result[0])
        self.assertIn('Timestamp', result[0])

    @patch('utils.extract.requests.get')
    def test_extract_gagal_koneksi(self, mock_get):
        """Test extract mengembalikan list meskipun koneksi gagal"""
        import requests
        mock_get.side_effect = requests.exceptions.RequestException("Connection error")

        result = extract_data("https://fashion-studio.dicoding.dev", total_pages=1)

        self.assertIsInstance(result, list)

    @patch('utils.extract.requests.get')
    def test_extract_halaman_kosong(self, mock_get):
        """Test extract saat halaman tidak memiliki produk"""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = '<html><body></body></html>'
        mock_get.return_value = mock_response

        result = extract_data("https://fashion-studio.dicoding.dev", total_pages=1)

        self.assertIsInstance(result, list)
        self.assertEqual(len(result), 0)

    @patch('utils.extract.requests.get')
    def test_extract_multiple_pages(self, mock_get):
        """Test ekstraksi dari beberapa halaman"""
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.text = '''
        <html>
          <div class="collection-card">
            <h3 class="product-title">T-shirt 1</h3>
            <span class="price">$10.00</span>
            <p>⭐ 4.5 / 5</p>
            <p>3 Colors</p>
            <p>Size: M</p>
            <p>Gender: Men</p>
          </div>
        </html>
        '''
        mock_get.return_value = mock_response

        result = extract_data("https://fashion-studio.dicoding.dev", total_pages=3)

        self.assertEqual(len(result), 3)

if __name__ == '__main__':
    unittest.main()