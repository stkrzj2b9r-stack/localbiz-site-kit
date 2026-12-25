"""Strict validation for the business config JSON."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path

THEMES = ("teal", "indigo", "rose", "amber")
REQUIRED = ("name", "tagline", "phone", "address", "hours", "services")
OPTIONAL = ("owner", "about", "faqs", "theme", "currency")
_PHONE_RE = re.compile(r"^\d{10,15}$")


class ConfigError(ValueError):
    """Raised when a config file is missing or malformed."""


@dataclass(frozen=True)
class Service:
    name: str
    price: float
    description: str = ""


@dataclass(frozen=True)
class Faq:
    question: str
    answer: str


@dataclass(frozen=True)
class BusinessConfig:
    name: str
    tagline: str
    phone: str
    address: str
    hours: str
    services: tuple[Service, ...]
    owner: str = ""
    about: str = ""
    faqs: tuple[Faq, ...] = field(default_factory=tuple)
    theme: str = "teal"
    currency: str = "₹"

    @property
    def whatsapp_url(self) -> str:
        return f"https://wa.me/{self.phone}"


def _require_str(data: dict, key: str) -> str:
    value = data[key]
    if not isinstance(value, str) or not value.strip():
        raise ConfigError(f"'{key}' must be a non-empty string")
    return value.strip()


def parse_config(data: object) -> BusinessConfig:
    if not isinstance(data, dict):
        raise ConfigError("config must be a JSON object")
    unknown = set(data) - set(REQUIRED) - set(OPTIONAL)
    if unknown:
        raise ConfigError(f"unknown field(s): {', '.join(sorted(unknown))}")
    missing = [key for key in REQUIRED if key not in data]
    if missing:
        raise ConfigError(f"missing required field(s): {', '.join(missing)}")

    phone = _require_str(data, "phone").replace("+", "").replace(" ", "")
    if not _PHONE_RE.match(phone):
        raise ConfigError("'phone' must be 10-15 digits including country code")

    raw_services = data["services"]
    if not isinstance(raw_services, list) or not raw_services:
        raise ConfigError("'services' must be a non-empty list")
    services = []
    for i, item in enumerate(raw_services):
        if not isinstance(item, dict) or "name" not in item or "price" not in item:
            raise ConfigError(f"services[{i}] needs 'name' and 'price'")
        price = item["price"]
        if not isinstance(price, (int, float)) or isinstance(price, bool) or price < 0:
            raise ConfigError(f"services[{i}].price must be a non-negative number")
        services.append(
            Service(
                name=str(item["name"]).strip(),
                price=float(price),
                description=str(item.get("description", "")).strip(),
            )
        )

    faqs = []
    for i, item in enumerate(data.get("faqs", [])):
        if not isinstance(item, dict) or "question" not in item or "answer" not in item:
            raise ConfigError(f"faqs[{i}] needs 'question' and 'answer'")
        faqs.append(Faq(str(item["question"]).strip(), str(item["answer"]).strip()))

    theme = data.get("theme", "teal")
    if theme not in THEMES:
        raise ConfigError(f"'theme' must be one of: {', '.join(THEMES)}")

    return BusinessConfig(
        name=_require_str(data, "name"),
        tagline=_require_str(data, "tagline"),
        phone=phone,
        address=_require_str(data, "address"),
        hours=_require_str(data, "hours"),
        services=tuple(services),
        owner=str(data.get("owner", "")).strip(),
        about=str(data.get("about", "")).strip(),
        faqs=tuple(faqs),
        theme=theme,
        currency=str(data.get("currency", "₹")).strip() or "₹",
    )


def load_config(path: str | Path) -> BusinessConfig:
    try:
        text = Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise ConfigError(f"cannot read config: {exc}") from exc
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise ConfigError(f"config is not valid JSON: {exc}") from exc
    return parse_config(data)
