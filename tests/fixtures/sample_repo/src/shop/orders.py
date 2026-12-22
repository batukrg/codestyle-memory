"""Order handling for the sample shop."""

import json
from pathlib import Path

import requests

from shop.legacy import OrderStore
from . import legacy

MAX_ITEMS = 10


class OrderError(Exception):
    """An order could not be processed."""


def load_order(file_path: Path) -> dict:
    """Read one order."""
    try:
        return json.loads(file_path.read_text())
    except FileNotFoundError as exc:
        raise OrderError("missing order") from exc


def send_order(order: dict, url, *extra_args, **options) -> None:
    requests.post(url, json=order)
