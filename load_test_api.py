import numpy as np   # Basic stats
import requests      # To hit API
import sys           # To get command-line inputs
import time          # To keep track of how long we run
import threading     # For concurrent server requests

def main_function():
    # Input validation on duration - must be a float greater than 0
    # For true "production" code I'd probably want an upper-bound
    try:
        duration_seconds = float(sys.argv[1])
    except:
        print('Invalid value for duration - float')
        return False
    
    if duration_seconds <= 0:
        print('Invalid value for duration - positive')
        return False
    
    # Input validation on concurrent requests - must be an integer greater than 0
    # For true "production" code I'd probably want an upper-bound
    try:
        concurrent_requests = int(sys.argv[2])
    except:
        print('Invalid value for concurrent requests - integer')
        return False
    
    if concurrent_requests <= 0:
        print('Invalid value for concurrent requests - positive')
        return False
    
    # Start hitting the endpoint
    
    start_time = time.time()
    
    live_threads = []
    request_list = []
    counter = 0
    
    # This will stop making new requests at duration_seconds, but in-process requests
    # will still come back after. Would need to verify this is okay for our use case
    while time.time() < start_time + duration_seconds:
        # See if we can clean up any threads
        # I would want to dig into performance/robustness of this thread management
        # approach as opposed to more formal management
        for thread in list(live_threads):
            if not thread.is_alive():
                thread.join()
                live_threads.remove(thread)
        
        # Check for max concurrent requests
        if request_list.count(None) >= concurrent_requests:
            continue
        
        request_list.append(None)
        thread = threading.Thread(target=thread_worker, args=(request_list, counter))
        thread.start()
        live_threads.append(thread)
        counter += 1
    
    # Done hitting the endpoint, let's do the statistics
    # This is not particularly performant, but I think it is the most intuitive
    # Would need to determine performance constraints to justify rewriting
    
    request_list = [x for x in request_list if x is not None] # Exclude network errors
    total_requests = len(request_list)
    
    response_code_list = [x['response_code'] for x in request_list]
    response_code_set = set(response_code_list)
    response_code_dict = dict.fromkeys(response_code_set, 0)
    for code in response_code_dict:
        response_code_dict[code] = response_code_list.count(code)
    
    response_time_list = [x['response_time'] for x in request_list]
    response_time_50 = np.percentile(response_time_list, 50)
    response_time_95 = np.percentile(response_time_list, 95)
    response_time_99 = np.percentile(response_time_list, 99)
    
    qps = total_requests / duration_seconds
    
    # Generate report
    # Unclear if we need the report in any particular format
    # Printing out values for now since it's fastest
    
    print('Total requests: ' + str(total_requests))
    for code in response_code_dict:
        print(str(code) + ' responses: ' + str(response_code_dict[code]))
    print('Median latency: ' + str(response_time_50))
    print('95th percentile latency: ' + str(response_time_95))
    print('99th percentile latency: ' + str(response_time_99))
    print('Overall throughput (QPS): ' + str(qps))

def thread_worker(request_list, counter):
    try:
        response = requests.get('https://google.com/')
        
    # What's the best way to handle a network error for our use case?
    # For now, simply excluding the result
    except requests.RequestException as e:
        return False
    
    request_list[counter] = {
        'response_time': response.elapsed.total_seconds(), # Is this preferrable to manually tracking time.time() before/after?
        'response_code': response.status_code
    }

if __name__ == '__main__':
    main_function()