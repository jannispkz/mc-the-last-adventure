#!/bin/bash
docker exec mcshot bash -c "DISPLAY=:77 import -window root /game/shot.png"; cp $S/client/shot.png $S/$1
