import re


def clean_text(value):
	"""Normalize user-entered text before saving it."""
	return re.sub(r"\s+", " ", str(value or "")).strip()


def safe_filename(value):
	"""Return a filesystem-friendly name without path separators."""
	return re.sub(r"[^A-Za-z0-9_-]", "_", clean_text(value)).strip("_")
