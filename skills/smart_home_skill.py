devices = {
    "living room light": False,
    "bedroom light": False,
    "thermostat": False,
    "coffee maker": False
}

def toggle_device(device_name, state: bool):
    device_name = device_name.lower()
    for d in devices.keys():
        if d in device_name:
            devices[d] = state
            state_str = "on" if state else "off"
            return f"Turned {state_str} the {d}."
    return "I couldn't find that device."

def get_status(device_name):
    device_name = device_name.lower()
    for d in devices.keys():
        if d in device_name:
            state_str = "on" if devices[d] else "off"
            return f"The {d} is currently {state_str}."
    return "I couldn't find that device."

def get_all_devices():
    return devices
