
import fire

devices = {
    "temperature":{
    "status": "online",
    "value": 23
    },
    "light":{
        "status":"off",
        "value": 0
    },
    "humidity":{
        "status": "damp",
        "value": 50
    }
}

def list_devices():
    for device in devices:
        print(f"==>> device: {device}")



def status(device_name):
    if device_name in devices.keys():
        print(f"Device: {device_name}")
        print(f"Status: {devices[device_name]['status']}")
        print(f"Value: {devices[device_name]['value']}")
    else:
        print(f"device not found: {device_name}")


def turn_on(device_name):

    if device_name == "light":
        devices[device_name]['status'] = "on"
        print(f"{device_name} was turned on")
    else:
        print(f"can only turn on and off a light sensor")
def turn_off(device_name):
    if device_name == "light":
        devices[device_name]['status'] = "off"
        print(f"{device_name} was turned off")
    else:
        print(f"can only turn on and off a light sensor")


def set_temperature(temp):
    if isinstance(temp, (int, float)):
        if -50 <= temp <= 100:
            devices["temperature"]["value"] = temp
            print(f"temp was set to {temp}")
        else:
            print("temp must be between -50 and 100")
    else:
        print("arg must be a number")

        print(temp)


COMMANDS = {
    "list": list_devices,
    "status": status,
    "turn_on": turn_on,
    "turn_off": turn_off,
    "set_temperature": set_temperature
}


if __name__ == "__main__":
    fire.Fire(COMMANDS)
