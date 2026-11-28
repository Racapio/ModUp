"""Language for messages returned to the ModUp window."""

DEFAULT_LANGUAGE = "en"
_language = DEFAULT_LANGUAGE


def normalize_language(language):
    return "ru" if language == "ru" else DEFAULT_LANGUAGE


def select_language(language):
    global _language
    _language = normalize_language(language)
    return _language


def tr(russian, english, *values):
    message = english if _language == "en" else russian
    return message.format(*values) if values else message
