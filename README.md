# Elecrow GrowCube integration for Home Assistant
This is an integration for using [Elecrow GrowCube](https://shrsl.com/4qit4) devices in Home Assistant.

__Disclosure__: This is an affiliate link for [Hands on Katie](https://handsonkatie.com). If you make a purchase through this link, she may earn a small commission at no additional cost to you.

> Please note that a Growcube device can only be connected to one client at a time. That means you 
> will not be able to connect using the phone app while Home Assistant is running the integration, 
> or vice versa.

## Installation

### Marketplace (recommended)

Elecrow GrowCube isn't listed in the Home Assistant Marketplace yet, so you add this repository to it as a custom repository first (Home Assistant 2026.11 or newer).

Click the button to open this repository in the Marketplace, and confirm when Home Assistant asks to add it as a custom repository:

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=jonnybergdahl&category=Integration&repository=HomeAssistant_Growcube_Integration)

Or add it by hand:

1. Go to **Settings** > **Marketplace**
2. Open the menu (⋮) in the top right corner and select **Custom repositories**
3. Enter `https://github.com/jonnybergdahl/HomeAssistant_Growcube_Integration` as the repository, select **Integration** as the type, and select **Add**
4. Search for **Elecrow GrowCube** and open it
5. Select **Install**, check the version, and select **Install** again

No restart is needed. Home Assistant goes straight to the setup flow described below.

> On Home Assistant 2025.2 to 2026.10, use HACS instead: in HACS, open the menu (⋮) > **Custom repositories**, add the repository URL above with the type **Integration**, then search for **Elecrow GrowCube**, click **Download**, and restart Home Assistant. Older versions aren't supported.

### Manual

1. Copy the `custom_components/growcube` folder into your Home Assistant `config/custom_components/` directory
2. Restart Home Assistant

## Setup

> Close the phone app first, since a GrowCube can only be connected to one client at a time.

Home Assistant can discover a GrowCube on your network. It then shows up under **Settings** > **Devices & services** as a discovered device. Select **Add** to set it up.

Otherwise, click the button to add a GrowCube to Home Assistant.

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=growcube)

Click **OK** when Home Assistant asks if you want to set up Elecrow GrowCube.

![wizard1.png](https://raw.githubusercontent.com/jonnybergdahl/HomeAssistant_Growcube_Integration/main/images/wizard1.png)

Enter the host name or IP address of the GrowCube and click **Submit**.

![wizard2.png](https://raw.githubusercontent.com/jonnybergdahl/HomeAssistant_Growcube_Integration/main/images/wizard2.png)

You can also set it up manually:

1. Go to **Settings** > **Devices & services** > **Add integration**
2. Search for **Elecrow GrowCube**
3. Enter the host name or IP address of the GrowCube
4. Click **Submit**

## Getting help

You can file bugs in the [issues section on Github](https://github.com/jonnybergdahl/HomeAssistant_Growcube_Integration/issues).

You can also reach me at [#jonnys-place](https://discord.gg/SeHKWPu9Cw) on Brian Lough's Discord.

## Sensors and services

![device1.png](https://raw.githubusercontent.com/jonnybergdahl/HomeAssistant_Growcube_Integration/main/images/device1.png)

### Sensors 

The integration adds sensors for temperature, humidity and four sensors for moisture.

![sensors1.png](https://raw.githubusercontent.com/jonnybergdahl/HomeAssistant_Growcube_Integration/main/images/sensors1.png)

### Diagnostics

The diagnostics sensors includes things such as device lock, sensor disconnect warnings and pump blocked warnings.

![diagnostics1.png](https://raw.githubusercontent.com/jonnybergdahl/HomeAssistant_Growcube_Integration/main/images/diagnostics1.png)

### Controls

There are controls to let you manually water a plant. Thee will activate the pump for 5 seconds for a given outlet.

![controls1.png](https://raw.githubusercontent.com/jonnybergdahl/HomeAssistant_Growcube_Integration/main/images/controls1.png)

### Services

There are also services for manual watering and setup of automatic watering modes.

#### Water plant

This is a service for watering a plant, to be used in automations.

![waterplant.png](https://raw.githubusercontent.com/jonnybergdahl/HomeAssistant_Growcube_Integration/main/images/waterplant.png)

Use channel names A-D and a duration value in seconds.

#### Smart watering

This is a service to set smart watering for a plant, to be used to setup min and max
moisture levels for the plant.

![smartwatering.png](https://raw.githubusercontent.com/jonnybergdahl/HomeAssistant_Growcube_Integration/main/images/smartwatering.png)

Use channel names A-D and set moisture percentages for min and max values. Use the All day switch to allow watering during daylight.

#### Scheduled watering

This a service to setup scheduled watering for a plant, to be used to setup a fixed interval and duration for watering. 

![scheduledwatering.png](https://raw.githubusercontent.com/jonnybergdahl/HomeAssistant_Growcube_Integration/main/images/scheduledwatering.png)

Use channel names A-D, set a watering duration in seconds, and an interval in hours.

#### Delete watering

This is a service to remove smart or scheduled watering for a plant. 

![deletewatering](https://raw.githubusercontent.com/jonnybergdahl/HomeAssistant_Growcube_Integration/main/images/deletewatering.png)

Use channel named A-D.
