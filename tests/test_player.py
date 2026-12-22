"""Unit tests for Home Assistant integration player playback logic."""

from __future__ import annotations

from unittest.mock import AsyncMock, MagicMock, patch

import pytest

from .ha_fakes import install_fake_homeassistant

install_fake_homeassistant()

from custom_components.home_intercom.player import (  # noqa: E402
    SUPPORT_PLAY_MEDIA,
    SUPPORT_REPEAT_SET,
    _is_ma_player,
    play_announcement,
)


def _make_hass(
    entity_id: str,
    *,
    state: str = "playing",
    attrs: dict | None = None,
    platform: str | None = None,
) -> MagicMock:
    hass = MagicMock()
    st = MagicMock()
    st.state = state
    st.attributes = dict(attrs or {})
    hass.states.get.side_effect = lambda eid: st if eid == entity_id else None
    hass.services.async_call = AsyncMock()

    def _schedule_bg(coro, _name=None):
        coro.close()
        return MagicMock()

    hass.async_create_background_task.side_effect = _schedule_bg

    reg = MagicMock()
    if platform is None:
        reg.async_get.return_value = None
    else:
        entry = MagicMock()
        entry.platform = platform
        reg.async_get.return_value = entry
    hass._fake_entity_registry = reg
    return hass


class TestIsMAPlayer:
    def test_detects_via_app_id(self) -> None:
        hass = _make_hass("media_player.kitchen", platform="other")
        with patch(
            "homeassistant.helpers.entity_registry.async_get",
            return_value=hass._fake_entity_registry,
        ):
            assert _is_ma_player(hass, "media_player.kitchen", {"app_id": "music_assistant"})

    def test_detects_via_mass_player_type_when_spotify_connect_active(self) -> None:
        hass = _make_hass("media_player.kitchen", platform=None)
        attrs = {
            "app_id": "spotify_connect--02:00:00:00:00:01",
            "mass_player_type": "player",
        }
        with patch(
            "homeassistant.helpers.entity_registry.async_get",
            return_value=hass._fake_entity_registry,
        ):
            assert _is_ma_player(hass, "media_player.kitchen", attrs)

    def test_detects_via_entity_registry_platform(self) -> None:
        hass = _make_hass("media_player.kitchen", platform="music_assistant")
        attrs = {"app_id": "spotify_connect--02:00:00:00:00:01"}
        with patch(
            "homeassistant.helpers.entity_registry.async_get",
            return_value=hass._fake_entity_registry,
        ):
            assert _is_ma_player(hass, "media_player.kitchen", attrs)

    def test_false_for_non_ma_player(self) -> None:
        hass = _make_hass("media_player.living", platform="cast")
        attrs = {"app_id": "Spotify", "supported_features": SUPPORT_PLAY_MEDIA}
        with patch(
            "homeassistant.helpers.entity_registry.async_get",
            return_value=hass._fake_entity_registry,
        ):
            assert not _is_ma_player(hass, "media_player.living", attrs)


class TestPlayAnnouncementRouting:
    @pytest.mark.asyncio
    async def test_ma_player_on_spotify_connect_uses_ma_play_announcement(self) -> None:
        eid = "media_player.ground_floor"
        hass = _make_hass(
            eid,
            attrs={
                "app_id": "spotify_connect--02:00:00:00:00:01",
                "mass_player_type": "player",
                "supported_features": SUPPORT_PLAY_MEDIA | SUPPORT_REPEAT_SET,
            },
            platform="music_assistant",
        )
        with patch(
            "homeassistant.helpers.entity_registry.async_get",
            return_value=hass._fake_entity_registry,
        ):
            result = await play_announcement(
                hass,
                eid,
                "http://ha:8123/local/home_intercom_audio/intercom_kitchen.wav",
                2.0,
                audio_url_with_chime=(
                    "http://ha:8123/local/home_intercom_audio/intercom_kitchen_chime.wav"
                ),
                duration_with_chime=3.0,
                announce_volume=60,
            )

        assert result.ok is True
        hass.services.async_call.assert_awaited_once_with(
            "music_assistant",
            "play_announcement",
            {
                "entity_id": eid,
                "url": "http://ha:8123/local/home_intercom_audio/intercom_kitchen.wav",
                "use_pre_announce": True,
                "announce_volume": 60,
            },
            blocking=True,
        )

    @pytest.mark.asyncio
    async def test_standard_player_passes_top_level_announce_true(self) -> None:
        eid = "media_player.living_cast"
        hass = _make_hass(
            eid,
            attrs={
                "app_id": "Spotify",
                "supported_features": SUPPORT_PLAY_MEDIA | SUPPORT_REPEAT_SET,
            },
            platform="cast",
        )
        with patch(
            "homeassistant.helpers.entity_registry.async_get",
            return_value=hass._fake_entity_registry,
        ):
            result = await play_announcement(
                hass,
                eid,
                "http://ha:8123/local/home_intercom_audio/intercom_living.wav",
                2.0,
                audio_url_with_chime=(
                    "http://ha:8123/local/home_intercom_audio/intercom_living_chime.wav"
                ),
                duration_with_chime=3.0,
            )

        assert result.ok is True
        hass.services.async_call.assert_awaited_once_with(
            "media_player",
            "play_media",
            {
                "entity_id": eid,
                "media_content_id": (
                    "http://ha:8123/local/home_intercom_audio/intercom_living_chime.wav"
                ),
                "media_content_type": "music",
                "announce": True,
            },
            blocking=True,
        )
