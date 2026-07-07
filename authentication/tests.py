from django.test import SimpleTestCase

from core import settings


class DatabaseUrlNormalizationTests(SimpleTestCase):
    def test_database_url_with_special_characters_is_normalized(self):
        raw_url = 'postgresql://postgres:a@84A25m62!@db.example.com:5432/postgres'
        normalized_url = settings.normalize_database_url(raw_url)

        self.assertEqual(normalized_url, 'postgresql://postgres:a%4084A25m62%21@db.example.com:5432/postgres')
