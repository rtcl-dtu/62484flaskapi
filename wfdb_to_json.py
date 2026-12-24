#data lives in ./62484test/ecg-id-database-1.0.0/
#/Users/rtcl/DTU/autumn2026/62484test/ecg-id-database-1.0.0/Person_0{i}/rec_5
#intended to run in the venv ./62484test/62484flaskapi/62484_python
import numpy as np
import pandas as pd
import wfdb
import json

for i in range(1,10):
    print(f"/Users/rtcl/DTU/autumn2026/62484test/ecg-id-database-1.0.0/Person_0{i}/rec_1")
    signal, info = wfdb.rdsamp(f'/Users/rtcl/DTU/autumn2026/62484test/ecg-id-database-1.0.0/Person_0{i}/rec_1',
                            channels=[0, 1],
                            sampfrom=0)
    info["time_length_mins"]=600
    structure = {"info":info,
                 "rawdata":signal[:,0].tolist(),"filterdata":signal[:,1].tolist()}
    with open(f"/Users/rtcl/DTU/autumn2026/reshaped_ecg_data/datafile_Person_0{i}.json", "w") as f:
        json.dump(structure,f)
