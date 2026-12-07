#!/bin/bash
# Starts the map server. "./start.sh fresh" resets the map first, so you can play it again from the beginning.
# The short first map is still in ./world (set level-name=world in server.properties to play it again).
cd "$(dirname "$0")" || exit 1
if [ "$1" = fresh ]; then rm -rf ./world2 && cp -r "../dist/The Last Adventure" ./world2; fi
exec "$HOME/.var/app/org.prismlauncher.PrismLauncher/data/PrismLauncher/java/java-runtime-epsilon/bin/java" -Xms1G -Xmx2G -jar server.jar nogui
