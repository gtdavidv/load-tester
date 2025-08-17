This is a quick exercise done to hit a theoretical API and collect metrics on the responses.

# Nature of response
I have attempted to satisfy the explicit requirements of the prompt as I typically would
in my real work: quickly and intuitively with a mind to immediate impact and an iterative
approach. I have flagged several places in the code where I would consider continued
refinement, if appropriate.

# Description
I have created a Python script that takes in a duration (in seconds) and a concurrency
limit. The script sends requests to the specified API and reports back on number of
requests, response types, latency values, and request/response rate.

Note that the test API endpoint has been hard-coded into the script, but could be moved
to an input variable if helpful.

# How to run
Use the included run_dv.sh script, which launches a Docker container to run the Python
script (note that the script is very light on dependencies and could likely run in any
Python environment). The run time and concurrency limit are provided as variables,
respectively, at the end of the "docker run" command in run_dv.sh.