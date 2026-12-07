#!/bin/bash
# key.sh <xdotool args...> inside the client container
docker exec mcshot bash -c "DISPLAY=:77 xdotool $*"
