 #!/bin/bash

docker build . -t load-tester
docker run --rm --network=host load-tester 15 100
