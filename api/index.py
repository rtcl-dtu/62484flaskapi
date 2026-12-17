from flask import Flask, jsonify
import os
import psycopg
from dotenv import load_dotenv
import numpy as np
from scipy import signal

load_dotenv()

def process_data(ekg_list_in):
    print(type(ekg_list_in))
    ekg_data = np.array(ekg_list_in)
    Fs = 500 # Samplingsfrekvens
    t = np.arange(0, len(ekg_list_in)) / Fs # Tid i sekunder
    Fc = 5 # Cutoff-frekvensen i Hz
    numtaps = 301 # Antal koefficienter
    print(len(ekg_list_in)) # Tid i sekunder    
    h_hp = signal.firwin(numtaps, Fc, fs=Fs, pass_zero=False) # Design high-pass filter
    print(h_hp)
    filtered_bw = signal.filtfilt(h_hp, [1], ekg_data) # Fjern Baseline Wander

    w0 = 50 # Notch-frekvens
    Bw = 5 # Båndbredde
    Q = w0 / Bw # Quality Factor
    
    b, a = signal.iirnotch(w0, Q, fs=Fs) # Design notch-filter
    filtered_pl = signal.filtfilt(b, a, filtered_bw)

    h = np.ones(8) / 8 # Glidende gennemsnit filter
    filtered_emg = signal.filtfilt(h, [1], filtered_pl) # Fjern EMG-støj
    ekg_list_out = filtered_emg.tolist()
    return(ekg_list_out)
    
app = Flask(__name__)

@app.route('/')
def home():
    return 'Hello, World!'

@app.route('/about')
def about():
    return 'About'

@app.route('/flaskapi/status')
def status():
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT cpr from patients LIMIT 1")
            return(jsonify( cpr=cur.fetchall(), status=200, mimetype='application/json'))


@app.route('/flaskapi/<int:this_id>',methods=["GET"])
def process_from_id(this_id): #AARGH ID IS A RESERVED WORD
    print(f"getting id = {this_id}")
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        with conn.cursor() as cur:
            #print([(row[0],type(row[1][2])) for row in cur.fetchall()])
            #got stuck here for a bit. turns out psql from python does not like f-strings! try to use the %s operator instead.
            this_row = cur.execute("""
            SELECT ekg_raw, ekg_filtered, id
            FROM patients
            WHERE id=%s
            LIMIT 1
            """,
            [this_id]).fetchone()
            print(type(this_row[0][0]))
            if (this_row is None):                
                return("id not found in db")
            rawdata=this_row[0]
            filterdata=this_row[1]            
            if (filterdata is None):
                filterdata = process_data(rawdata)
                cur.execute("UPDATE patients SET ekg_filtered=%s WHERE id=%s;",[filterdata,this_id])
            return(jsonify(id=this_id,ekg_filtered=filterdata, status=200, mimetype='application/json'))
