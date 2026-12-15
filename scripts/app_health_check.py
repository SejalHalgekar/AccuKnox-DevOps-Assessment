import urllib.request
import time
import sys

URL = 'http://localhost:4499'

print('WIS ECOW APPLICATION HEALTH CHECK')
print('URL:', URL)

start = time.time()

try:
    response = urllib.request.urlopen(URL, timeout=5)
    elapsed = time.time() - start

    print('HTTP Status Code:', response.status)
    print(f'Response Time: {elapsed:.3f} seconds')

    if response.status == 200:
        print('Application Status: HEALTHY')
    else:
        print('Application Status: UNHEALTHY')
        sys.exit(1)

except Exception as error:
    print('Application Status: UNHEALTHY')
    print('Error:', error)
    sys.exit(1)
