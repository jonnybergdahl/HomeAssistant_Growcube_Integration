"""Tests for the Growcube config flow."""
from unittest.mock import patch

import pytest
from homeassistant.config_entries import SOURCE_DHCP, SOURCE_USER
from homeassistant.const import CONF_HOST
from homeassistant.data_entry_flow import FlowResultType
from homeassistant.helpers.service_info.dhcp import DhcpServiceInfo
from pytest_homeassistant_custom_component.common import MockConfigEntry

from custom_components.growcube.const import DOMAIN

HOST = "192.168.1.100"
# The device ID is the last three bytes of the MAC address, in decimal
DEVICE_ID = str(0x123456)
DISCOVERY = DhcpServiceInfo(ip=HOST, hostname="esp_123456", macaddress="4c7525123456")


@pytest.fixture(autouse=True)
def custom_integrations(enable_custom_integrations):
    """Let Home Assistant load the integration."""


@pytest.fixture(autouse=True)
def mock_setup_entry():
    """Keep created entries from connecting."""
    with patch("custom_components.growcube.async_setup_entry", return_value=True) as mock:
        yield mock


@pytest.fixture
def mock_get_device_id():
    """Mock the connection to the device."""
    with patch(
        "custom_components.growcube.config_flow.GrowcubeDataCoordinator.get_device_id",
        return_value=(True, DEVICE_ID),
    ) as mock:
        yield mock


async def start_discovery(hass):
    return await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_DHCP}, data=DISCOVERY
    )


async def test_discovery_asks_before_adding(hass, mock_get_device_id):
    """A discovered device is only added when the user confirms it."""
    result = await start_discovery(hass)

    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "discovery_confirm"
    assert result["description_placeholders"] == {"host": HOST}
    assert not hass.config_entries.async_entries(DOMAIN)

    result = await hass.config_entries.flow.async_configure(result["flow_id"], {})

    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == HOST
    assert result["data"] == {CONF_HOST: HOST}
    assert result["result"].unique_id == DEVICE_ID
    mock_get_device_id.assert_called_once_with(HOST)


@pytest.mark.parametrize("old_host", [HOST, "192.168.1.50"])
async def test_discovery_does_not_connect_to_a_configured_device(hass, mock_get_device_id, old_host):
    """A configured device only gets its address updated."""
    entry = MockConfigEntry(domain=DOMAIN, unique_id=DEVICE_ID, data={CONF_HOST: old_host})
    entry.add_to_hass(hass)

    result = await start_discovery(hass)

    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "already_configured"
    assert entry.data[CONF_HOST] == HOST
    mock_get_device_id.assert_not_called()


async def test_discovery_ignores_other_devices(hass, mock_get_device_id):
    """Other ESP devices match the DHCP patterns but don't answer as a Growcube."""
    mock_get_device_id.return_value = (False, "Connection refused")

    result = await start_discovery(hass)

    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "cannot_connect"


async def test_user_can_add_a_device_that_is_also_discovered(hass, mock_get_device_id):
    """A discovery waiting for confirmation doesn't block adding by hand."""
    await start_discovery(hass)

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}, data={CONF_HOST: HOST}
    )

    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["result"].unique_id == DEVICE_ID
    # The waiting discovery is gone
    assert not hass.config_entries.flow.async_progress_by_handler(DOMAIN)


async def test_user_flow_recovers_from_an_error(hass, mock_get_device_id):
    """The form is shown again after a failed connection."""
    mock_get_device_id.return_value = (False, "cannot_connect")
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}, data={CONF_HOST: HOST}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {CONF_HOST: "cannot_connect"}

    mock_get_device_id.return_value = (True, DEVICE_ID)
    result = await hass.config_entries.flow.async_configure(result["flow_id"], {CONF_HOST: HOST})
    assert result["type"] is FlowResultType.CREATE_ENTRY


async def test_user_flow_already_configured(hass, mock_get_device_id):
    """The same device can't be added twice."""
    MockConfigEntry(domain=DOMAIN, unique_id=DEVICE_ID, data={CONF_HOST: HOST}).add_to_hass(hass)

    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": SOURCE_USER}, data={CONF_HOST: HOST}
    )

    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "already_configured"
