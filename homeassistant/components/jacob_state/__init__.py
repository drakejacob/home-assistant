"""Test integration for home assistant."""

DOMAIN = "jacob_state"


def setup(hass, config):
    """Initialize the jacob_state integration."""
    hass.states.set("jacob_state.world", "Peppercorn")

    # Return boolean to indicate that initialization was successful.
    return True
