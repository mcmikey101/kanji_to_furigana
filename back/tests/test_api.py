from fastapi.testclient import TestClient
from unittest.mock import patch

from back.app.main import app

client = TestClient(app)


@patch("back.app.main.pipeline.process")
def test_furigana_endpoint(mock_process):
    mock_process.return_value = {
        "translation": "My cat is cute.",
        "token_metadata": [
            {
                "surface": "私",
                "dict_form": "私",
                "has_kanji": True,
                "pos": "Pronoun",
                "reading_hiragana": "わたし",
                "reading_katakana": "ワタクシ",
                "reading_romaji": "watashi"
            }
        ]
    }

    response = client.post(
        "/furigana",
        json={
            "text": "私の猫は可愛い"
        }
    )

    assert response.status_code == 200

    assert response.json() == {
        "translation": "My cat is cute.",
        "token_metadata": [
            {
                "surface": "私",
                "dict_form": "私",
                "has_kanji": True,
                "pos": "Pronoun",
                "reading_hiragana": "わたし",
                "reading_katakana": "ワタクシ",
                "reading_romaji": "watashi"
            }
        ]
    }

    mock_process.assert_called_once_with("私の猫は可愛い")