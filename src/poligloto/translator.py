from typing import cast

import deepl

# Maps human-readable language names to DeepL target language codes
_LANGUAGE_MAP: dict[str, str] = {
    "english": "EN-US",
    "british english": "EN-GB",
    "german": "DE",
    "french": "FR",
    "spanish": "ES",
    "italian": "IT",
    "portuguese": "PT-BR",
    "dutch": "NL",
    "polish": "PL",
    "russian": "RU",
    "japanese": "JA",
    "chinese": "ZH",
    "korean": "KO",
}


def _resolve_language(language: str) -> str:
    return _LANGUAGE_MAP.get(language.strip().lower(), language)


def translate(texts: list[str], target_language: str, api_key: str) -> list[str]:
    if not texts:
        return []

    target_code = _resolve_language(target_language)
    translator = deepl.Translator(api_key)
    raw = translator.translate_text(texts, target_lang=target_code)
    results = cast("list[deepl.TextResult]", raw if isinstance(raw, list) else [raw])
    return [r.text for r in results]
