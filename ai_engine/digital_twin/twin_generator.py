# Fuses visual mapping and electrical telemetry
# Constructs the complete Digital Twin object
"""
RE:BOOT Digital Twin Generator

Converts detected PCB components into
a functional electronic system map.
"""


import json
from datetime import datetime



# ===================================
# Component Knowledge Database
# ===================================


COMPONENT_DATABASE = {

    "ic": {
        "system": "processing",
        "importance": 10,
        "description": "Microcontroller or integrated processing unit"
    },

    "capacitor": {
        "system": "power_filter",
        "importance": 6,
        "description": "Filtering and energy storage component"
    },

    "resistor": {
        "system": "signal_conditioning",
        "importance": 5,
        "description": "Signal control component"
    },

    "connector": {
        "system": "interface",
        "importance": 7,
        "description": "External connectivity interface"
    },

    "diode": {
        "system": "protection",
        "importance": 6,
        "description": "Protection and current control"
    },

    "transistor": {
        "system": "switching",
        "importance": 7,
        "description": "Switching/amplification element"
    },

    "relay": {
        "system": "actuation",
        "importance": 8,
        "description": "Electrical switching actuator"
    },

    "display": {
        "system": "user_interface",
        "importance": 6,
        "description": "Visual output module"
    },

    "sensor": {
        "system": "sensing",
        "importance": 8,
        "description": "Data acquisition component"
    }

}



# ===================================
# Digital Twin Generator
# ===================================


class DigitalTwin:


    def __init__(self):

        self.database = COMPONENT_DATABASE



    def map_component(self, component):

        name = component["name"].lower()


        if name in self.database:

            info = self.database[name]

        else:

            info = {

                "system":"unknown",
                "importance":3,
                "description":"Unknown electronic component"

            }


        return {


            "id":
            component["id"],


            "component":
            name,


            "functional_system":
            info["system"],


            "importance":
            info["importance"],


            "description":
            info["description"],


            "confidence":
            component["confidence"],


            "position":
            {

                "x":
                component["center"][0],

                "y":
                component["center"][1]

            },


            "health":
            "unknown"

        }



    def generate(self, detection_json):


        twin_components = []


        for component in detection_json["components"]:

            twin_components.append(
                self.map_component(component)
            )


        twin = {


            "board_id":
            detection_json["board_id"],


            "created":
            datetime.now().isoformat(),


            "digital_twin_status":
            "generated",


            "total_components":
            len(twin_components),


            "subsystems":
            self.get_subsystems(twin_components),


            "components":
            twin_components


        }


        return twin



    def get_subsystems(self, components):


        systems = {}


        for c in components:


            system = c["functional_system"]


            if system not in systems:

                systems[system] = 0


            systems[system] += 1


        return systems




# ===================================
# Test Mode
# ===================================


if __name__ == "__main__":


    detector_output = {

        "board_id":"RB-001",

        "components":[

            {
                "id":"C1",
                "name":"ic",
                "confidence":96,
                "center":[200,150]
            },

            {
                "id":"C2",
                "name":"capacitor",
                "confidence":92,
                "center":[120,80]
            },

            {
                "id":"C3",
                "name":"connector",
                "confidence":90,
                "center":[300,200]
            }

        ]

    }


    twin = DigitalTwin()


    output = twin.generate(
        detector_output
    )


    print(
        json.dumps(
            output,
            indent=4
        )
    )