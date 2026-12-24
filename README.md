# 62484 Example Flask API

This project has been created using Python and a small web framework
called Flask.
Flask uses a specialized Python runtime called WSGI to process incoming and outgoing
messages to and from a web server. It has a lot of similarities in structure to
how Express works and you will find a lot of analogous functionality
between Express and Flask.

This is a small example project that can be cloned and deployed to Vercel.
It is written in Python to allow you to use the signal processing techniques you learned in your Signal Processing class.
Once deployed, it exposes a small API endpoint `/flaskapi/process` that takes in a json file with an array of floats named "data".
The content of the "data" field is then fed into a python function `signal_processing_function(data_list_in)` to do all the signal processing.
It's then returned back to the sender with a "data\_out" field containing the processed signal.

This function `signal_processing_function()` takes in a python list, and outputs a python list - all converstions to np.array and all scipy.signal are intended to work inside this function.

If you wish to connect this project to a database it is worth
mentioning that SSL mode verify full does not work using the Python
postgrass connector the local environment variable database URL will
have to be changed back to SSL mode require in the Python environment
file and in any required vercel projects.


# wfdb\_to\_json.py

Included in this repository is a small script to translate between the
files found in the physionet database and a plain json file.
wfdb to json.py can translate these files to a single combined json file.
Each of the files as downloaded contains three files per recording.

-   a header file (.hea)
-   an attribute file (.atr)
-   and a data file (.dat)

All three of these files are encoded as binaries and can't be read as regular text files.
In addition as far as I can tell (ie. from time of writing  <span class="timestamp-wrapper"><span class="timestamp">&lt;12/18/26 Fri&gt;</span></span>), there is no equivalent javascript-based way to easily read this file format.
The data files contain the actual raw data of the EKG files and the other two files contain the metadata. 

These json files are designed to work with the Python API as written.
You will need to rewrite the paths in the script to make them work on your own computer so that you can upload them whenever you wish to test your programs. 
I will upload a version of this script that can be called from the command line when I get a chance.


# TODO deploying this locally

TODO


# deploying this on vercel

Deploying this on Vercel isn't as simple as it is for express.js but it's close!

Firstly be sure to fork this into a git repository you or a member of
your team has control of. Deploy your own fork of this codebase to a Vercel account you or a member of your team control.
You will notice that the code for `index.py` is inside of a folder named "api"

    ./
    ├── 62484_python
    │   \__ bin
    ├── api
    │   └── index.py
    ├── README.md
    ├── requirements.txt
    ├── vercel.json
    └── wfdb_to_json.py

You will need to indicate to vercel that the root directory for this folder is in the `api` folder.
With some luck the vercel.json file will propagate that information
to your project automatically, however this can be done manually by
setting the root directory of your project in Vercel to the API folder of this
code base.

# 62484 Example Flask API

This project has been created using Python and a small web framework
called Flask.
Flask uses a specialized Python runtime called WSGI to process incoming and outgoing
messages to and from a web server. It has a lot of similarities in structure to
how Express works and you will find a lot of analogous functionality
between Express and Flask.

This is a small example project that can be cloned and deployed to Vercel.
It is written in Python to allow you to use the signal processing techniques you learned in your Signal Processing class.
Once deployed, it exposes a small API endpoint `/flaskapi/process` that takes in a json file with an array of floats named "data".
The content of the "data" field is then fed into a python function `signal_processing_function(data_list_in)` to do all the signal processing.
It's then returned back to the sender with a "data\_out" field containing the processed signal.

This function `signal_processing_function()` takes in a python list, and outputs a python list - all converstions to np.array and all scipy.signal are intended to work inside this function.

If you wish to connect this project to a database it is worth
mentioning that SSL mode verify full does not work using the Python
postgrass connector the local environment variable database URL will
have to be changed back to SSL mode require in the Python environment
file and in any required vercel projects.


# wfdb\_to\_json.py

Included in this repository is a small script to translate between the
files found in the physionet database and a plain json file.
wfdb to json.py can translate these files to a single combined json file.
Each of the files as downloaded contains three files per recording.

-   a header file (.hea)
-   an attribute file (.atr)
-   and a data file (.dat)

All three of these files are encoded as binaries and can't be read as regular text files.
In addition as far as I can tell (ie. from time of writing  <span class="timestamp-wrapper"><span class="timestamp">&lt;12/18/26 Fri&gt;</span></span>), there is no equivalent javascript-based way to easily read this file format.
The data files contain the actual raw data of the EKG files and the other two files contain the metadata. 

These json files are designed to work with the Python API as written.
You will need to rewrite the paths in the script to make them work on your own computer so that you can upload them whenever you wish to test your programs. 
I will upload a version of this script that can be called from the command line when I get a chance.


# TODO deploying this locally

TODO


# deploying this on vercel

Deploying this on Vercel isn't as simple as it is for express.js but it's close!

Firstly be sure to fork this into a git repository you or a member of
your team has control of. Deploy your own fork of this codebase to a Vercel account you or a member of your team control.
You will notice that the code for `index.py` is inside of a folder named "api"

    ./
    ├── 62484_python
    │   \__ bin
    ├── api
    │   └── index.py
    ├── README.md
    ├── requirements.txt
    ├── vercel.json
    └── wfdb_to_files.py

You will need to indicate to vercel that the root directory for this folder is in the `api` folder.
With some luck the vercel.json file will propagate that information
to your project automatically, however this can be done manually by
setting the root directory of your project in Vercel to the API folder of this
code base.
