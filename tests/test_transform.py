import unittest
import pandas as pd
from utils.transform import transform_data

class TestTransform(unittest.TestCase):

    def get_sample_data(self):
        """Data sample yang valid untuk testing"""
        return [
            {
                'Title': 'T-shirt 1',
                'Price': '$10.00',
                'Rating': '4.5 / 5',
                'Colors': '3 Colors',
                'Size': 'Size: M',
                'Gender': 'Gender: Men',
                'Timestamp': '2026-01-01T00:00:00'
            },
            {
                'Title': 'Hoodie 2',
                'Price': '$20.00',
                'Rating': '3.8 / 5',
                'Colors': '2 Colors',
                'Size': 'Size: L',
                'Gender': 'Gender: Women',
                'Timestamp': '2026-01-01T00:00:00'
            }
        ]

    def test_transform_berhasil(self):
        """Test transformasi berhasil menghasilkan DataFrame"""
        result = transform_data(self.get_sample_data())
        self.assertIsNotNone(result)
        self.assertIsInstance(result, pd.DataFrame)

    def test_transform_konversi_price_rupiah(self):
        """Test kolom Price dikonversi ke Rupiah (x16000)"""
        result = transform_data(self.get_sample_data())
        self.assertEqual(result['Price'].iloc[0], 10.00 * 16000)
        self.assertEqual(result['Price'].iloc[1], 20.00 * 16000)

    def test_transform_rating_float(self):
        """Test kolom Rating bertipe float"""
        result = transform_data(self.get_sample_data())
        self.assertEqual(result['Rating'].dtype, float)
        self.assertEqual(result['Rating'].iloc[0], 4.5)

    def test_transform_colors_integer(self):
        """Test kolom Colors bertipe integer"""
        result = transform_data(self.get_sample_data())
        self.assertEqual(result['Colors'].dtype, 'int64')
        self.assertEqual(result['Colors'].iloc[0], 3)

    def test_transform_size_bersih(self):
        """Test kolom Size tidak mengandung teks 'Size: '"""
        result = transform_data(self.get_sample_data())
        self.assertFalse(result['Size'].str.contains('Size:').any())
        self.assertEqual(result['Size'].iloc[0], 'M')

    def test_transform_gender_bersih(self):
        """Test kolom Gender tidak mengandung teks 'Gender: '"""
        result = transform_data(self.get_sample_data())
        self.assertFalse(result['Gender'].str.contains('Gender:').any())
        self.assertEqual(result['Gender'].iloc[0], 'Men')

    def test_transform_hapus_unknown_product(self):
        """Test data dengan Title 'Unknown Product' dihapus"""
        data = self.get_sample_data()
        data.append({
            'Title': 'Unknown Product',
            'Price': '$5.00',
            'Rating': '3.0 / 5',
            'Colors': '1 Colors',
            'Size': 'Size: S',
            'Gender': 'Gender: Men',
            'Timestamp': '2026-01-01T00:00:00'
        })
        result = transform_data(data)
        self.assertNotIn('Unknown Product', result['Title'].values)

    def test_transform_hapus_invalid_rating(self):
        """Test data dengan Rating invalid dihapus"""
        data = self.get_sample_data()
        data.append({
            'Title': 'Jacket 3',
            'Price': '$15.00',
            'Rating': 'Invalid Rating / 5',
            'Colors': '3 Colors',
            'Size': 'Size: XL',
            'Gender': 'Gender: Unisex',
            'Timestamp': '2026-01-01T00:00:00'
        })
        result = transform_data(data)
        self.assertEqual(len(result), 2)

    def test_transform_hapus_duplikat(self):
        """Test data duplikat dihapus"""
        data = self.get_sample_data()
        data.append(data[0].copy())
        result = transform_data(data)
        self.assertEqual(len(result), 2)

    def test_transform_data_kosong(self):
        """Test transform dengan data kosong mengembalikan None"""
        result = transform_data([])
        self.assertIsNone(result)

    def test_transform_tidak_ada_null(self):
        """Test hasil transformasi tidak memiliki nilai null"""
        result = transform_data(self.get_sample_data())
        self.assertFalse(result.isnull().any().any())

if __name__ == '__main__':
    unittest.main()