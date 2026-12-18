from flask import Flask, jsonify, request
import os
#import psycopg
from dotenv import load_dotenv
import numpy as np
from scipy import signal
#quick note before running this locally on a mac: don't run this at port 5000 if you have apple music on
#accidentally starting the process killed most of a friday morning trying to figure out what was eating flask POSTs at that port

load_dotenv()

def signal_processing_function(data_list_in):
    print(type(data_list_in))

    #dummy operation to pretend something happened
    data_array_in = np.array(data_list_in) + np.ones(len(data_list_in))

    data_list_out = data_array_in.tolist()
    return(data_list_out)
    
app = Flask(__name__)

@app.route('/')
def home():
    #return a bit of basic documentation as well as the schema
    return 'Hello, World!???'

@app.route('/flaskapi/process',methods=["POST"])
def process():    
    # assume we're receiving getting a .json
    # should look like {..."data":[float,float,...]...}
    # print(request.data)
    # print(request.is_json)
    content = request.get_json()
    # print(content)
    data_in = content["data"]
    data_out = signal_processing_function(data_in)
    #return(jsonify(data=1, status=200, mimetype='application/json'))
    #print(jsonify(ekg_filtered=data_out, status=202, mimetype='application/json'))
    return(jsonify(ekg_filtered=data_out, status=202, mimetype='application/json'))



    

# @app.route('/flaskapi/<int:this_id>',methods=["GET"])
# def process_from_id(this_id): #AARGH ID IS A RESERVED WORD
#     #todo:disallow requests from sources without a specific key in .env
#     print(f"getting id = {this_id}")
#     with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
#         with conn.cursor() as cur:
#             #print([(row[0],type(row[1][2])) for row in cur.fetchall()])
#             #got stuck here for a bit. turns out psql from python does not like f-strings! try to use the %s operator instead.
#             this_row = cur.execute("""
#             SELECT ekg_raw, ekg_filtered, id
#             FROM patients
#             WHERE id=%s
#             LIMIT 1
#             """,
#             [this_id]).fetchone()
#             print(type(this_row[0][0]))
#             if (this_row is None):                
#                 return("id not found in db")
#             rawdata=this_row[0]
#             filterdata=this_row[1]
#             #todo: add a flag that allows recalculation of filtered data
#             if (filterdata is None ):
#                 filterdata = process_data(rawdata)
#                 cur.execute("UPDATE patients SET ekg_filtered=%s WHERE id=%s;",[filterdata,this_id])
#             return(jsonify(id=this_id,ekg_filtered=filterdata, status=200, mimetype='application/json'))
