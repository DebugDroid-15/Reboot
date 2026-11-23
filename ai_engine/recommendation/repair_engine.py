# Generates the step-by-step 'Surgery Plan'
# Recommends Retain/Reuse/Harvest tags
"""
RE:BOOT Repair Recommendation Engine

Acts as the electronic surgeon.

Input:
Diagnosis Report

Output:
Repair / Recovery Procedure
"""


import json
from datetime import datetime



# ======================================
# Repair Knowledge Database
# ======================================


REPAIR_DATABASE = {


    "ERR_VREG_THERMAL": {


        "procedure":[

            "Replace damaged voltage regulator",

            "Inspect input and output capacitors",

            "Verify power rail stability"

        ],


        "replace":[

            "Voltage Regulator"

        ],


        "preserve":[

            "Microcontroller",

            "PCB",

            "Connectors"

        ],


        "difficulty":

        "Intermediate"



    },


    "ERR_POWER_FAILURE": {


        "procedure":[

            "Check power input",

            "Inspect protection components",

            "Repair damaged power section"

        ],


        "replace":[

            "Damaged power components"

        ],


        "preserve":[

            "Processing unit",

            "Communication section"

        ],


        "difficulty":

        "Advanced"



    },


    "ERR_COMPONENT_DAMAGE": {


        "procedure":[

            "Identify damaged component",

            "Replace faulty component",

            "Perform functional test"

        ],


        "replace":[

            "Affected component"

        ],


        "preserve":[

            "Working subsystems"

        ],


        "difficulty":

        "Basic"



    }

}



# ======================================
# Repair Engine
# ======================================


class RepairEngine:



    def __init__(self):

        self.database = REPAIR_DATABASE



    def generate_plan(
        self,
        diagnosis_report
    ):


        repair_plans = []



        for fault in diagnosis_report["diagnosis"]:


            code = fault.get(
                "fault_code"
            )


            if code in self.database:


                repair_data = self.database[code]


                repair_plans.append({

                    "fault":

                    fault["name"],


                    "severity":

                    fault.get(
                        "severity",
                        "unknown"
                    ),


                    "procedure":

                    repair_data["procedure"],


                    "replace":

                    repair_data["replace"],


                    "preserve":

                    repair_data["preserve"],


                    "difficulty":

                    repair_data["difficulty"]

                })


        return {


            "patient_id":

            diagnosis_report["patient_id"],


            "generated_at":

            datetime.now().isoformat(),


            "recommended_action":

            "REPAIR",


            "repair_plan":

            repair_plans


        }



# ======================================
# TEST
# ======================================


if __name__=="__main__":



    sample_diagnosis = {


        "patient_id":

        "RB-001",


        "diagnosis":

        [

            {

            "fault_code":

            "ERR_VREG_THERMAL",


            "name":

            "Voltage Regulation Failure",


            "severity":

            "critical"

            }

        ]

    }



    engine = RepairEngine()


    result = engine.generate_plan(
        sample_diagnosis
    )


    print(
        json.dumps(
            result,
            indent=4
        )
    )