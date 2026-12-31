"""Fetch and embed pixel-art Pokémon sprites (PokeAPI / PokéEncyclopedia / PokéRogue sources)."""

from __future__ import annotations

import base64
import struct
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Optional, Tuple


ANIMATED_SPRITE_URL = (
    "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/"
    "versions/generation-v/black-white/animated/{dex_id}.gif"
)
STATIC_SPRITE_URL = (
    "https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/{dex_id}.png"
)


@dataclass(frozen=True)
class SpriteAsset:
    dex_id: int
    mime_type: str
    data_uri: str
    width: int
    height: int


def _parse_dimensions(raw: bytes, mime_type: str) -> Tuple[int, int]:
    if mime_type == "image/gif" and len(raw) >= 10 and raw[:3] == b"GIF":
        w = int.from_bytes(raw[6:8], "little")
        h = int.from_bytes(raw[8:10], "little")
        return max(1, w), max(1, h)
    if mime_type == "image/png" and len(raw) >= 24 and raw[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack("!II", raw[16:24])
        return max(1, w), max(1, h)
    return 64, 64


def _download(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "pokeparty-generator"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read()


def fetch_sprite(
    dex_id: int,
    animated: bool = True,
    cache_dir: Optional[Path] = None,
) -> SpriteAsset:
    """Fetch a Pokémon sprite and return it as a self-contained base64 data URI."""
    ext = "gif" if animated else "png"
    mime = "image/gif" if animated else "image/png"
    url = (ANIMATED_SPRITE_URL if animated else STATIC_SPRITE_URL).format(dex_id=dex_id)

    cached_path = (cache_dir / f"{dex_id}.{ext}") if cache_dir else None
    raw: Optional[bytes] = None

    if cached_path and cached_path.exists():
        raw = cached_path.read_bytes()
    else:
        try:
            raw = _download(url)
        except Exception:
            if animated:
                # Graceful fallback to static PNG if animated GIF is unavailable
                ext = "png"
                mime = "image/png"
                cached_path = (cache_dir / f"{dex_id}.{ext}") if cache_dir else None
                if cached_path and cached_path.exists():
                    raw = cached_path.read_bytes()
                else:
                    raw = _download(STATIC_SPRITE_URL.format(dex_id=dex_id))
            else:
                raise

        if cached_path and raw is not None:
            cached_path.parent.mkdir(parents=True, exist_ok=True)
            cached_path.write_bytes(raw)

    assert raw is not None
    w, h = _parse_dimensions(raw, mime)
    b64 = base64.b64encode(raw).decode("ascii")
    return SpriteAsset(
        dex_id=dex_id,
        mime_type=mime,
        data_uri=f"data:{mime};base64,{b64}",
        width=w,
        height=h,
    )
