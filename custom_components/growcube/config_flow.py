"""Config flow for the Growcube integration."""
from typing import Optional, Dict, Any

import voluptuous as vol
from homeassistant import config_entries
from homeassistant.config_entries import ConfigFlowResult
from homeassistant.helpers.service_info.dhcp import DhcpServiceInfo
from homeassistant.core import callback
from homeassistant.const import CONF_HOST
from homeassistant.data_entry_flow import FlowResult

from . import GrowcubeDataCoordinator
from .const import DOMAIN

DATA_SCHEMA = {
    vol.Required(CONF_HOST): str,
}


class GrowcubeConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Growcube config flow."""
    VERSION = 1

    _discovered_host: str

    async def async_step_dhcp(self, discovery_info: DhcpServiceInfo) -> ConfigFlowResult:
        """Handle DHCP discovery flow."""
        host = discovery_info.ip

        # The device ID is the last three bytes of the MAC address, so a
        # configured device is recognised without connecting to it. It only
        # serves one client, and the integration already holds that slot.
        await self.async_set_unique_id(str(int(discovery_info.macaddress[-6:], 16)))
        self._abort_if_unique_id_configured(updates={CONF_HOST: host})

        # Other ESP devices match the DHCP patterns too, so check that this
        # really is a Growcube
        result, device_id_or_error = await GrowcubeDataCoordinator.get_device_id(host)
        if not result:
            return self.async_abort(reason="cannot_connect")

        await self.async_set_unique_id(device_id_or_error)
        self._abort_if_unique_id_configured(updates={CONF_HOST: host})

        self._discovered_host = host
        self.context["title_placeholders"] = {"name": host}
        return await self.async_step_discovery_confirm()

    async def async_step_discovery_confirm(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Ask the user before adding a discovered device."""
        if user_input is not None:
            return self.async_create_entry(title=self._discovered_host,
                                           data={CONF_HOST: self._discovered_host})

        self._set_confirm_only()
        return self.async_show_form(
            step_id="discovery_confirm",
            description_placeholders={"host": self._discovered_host},
        )

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        """Handle a flow initialized by the user."""

        if not user_input:
            return await self._show_form()

        # Validate the user input.
        errors, device_id = await self._async_validate_user_input(user_input)
        if errors:
            # return self._show_form(errors)
            return await self._show_form(errors)

        # A discovered device waiting for confirmation must not block adding
        # the same device by hand
        await self.async_set_unique_id(device_id, raise_on_progress=False)
        self._abort_if_unique_id_configured(updates=user_input)

        return self.async_create_entry(title=user_input[CONF_HOST],
                                       data=user_input)

    async def _async_validate_user_input(self, user_input: dict[str, Any]) -> tuple[Dict[str, str], Optional[str]]:
        """Validate the user input."""
        errors = {}
        device_id = ""
        # No outer timeout: get_device_id bounds both the connect and the
        # handshake itself and reports failure as a value. The wait_for that
        # used to be here could fire first and raise TimeoutError out of the
        # flow, which HA surfaces as "unknown error" instead of a form error.
        result, value = await GrowcubeDataCoordinator.get_device_id(user_input[CONF_HOST])
        if not result:
            errors[CONF_HOST] = value
        else:
            device_id = value

        return errors, device_id

    async def _show_form(self, errors: dict[str, str] | None = None) -> ConfigFlowResult:
        """Show the form to the user."""
        return self.async_show_form(
            step_id="user",
            data_schema=vol.Schema(DATA_SCHEMA),
            errors=errors if errors else {}
        )
