#!/bin/bash
export DISPLAY=:78 LIBGL_ALWAYS_SOFTWARE=1 HOME=/game
Xvfb :78 -screen 0 1280x720x24 +extension GLX >/dev/null 2>&1 &
sleep 1; openbox >/dev/null 2>&1 &
cd /game
CP=/mc/client.jar; while read l; do CP=$CP:/mc/libraries/$l; done < /mc/classpath.txt; CP=$CP:/mc/libraries/$(tail -1 /mc/classpath.txt)
mkdir -p /tmp/n2/{java,jna,lwjgl,netty}
exec /java/bin/java -Xmx1800M --enable-native-access=ALL-UNNAMED --add-exports java.base/jdk.internal.misc=ALL-UNNAMED -Djava.library.path=/tmp/n2/java -Djna.tmpdir=/tmp/n2/jna -Dorg.lwjgl.system.SharedLibraryExtractPath=/tmp/n2/lwjgl -Dio.netty.native.workdir=/tmp/n2/netty -cp $CP net.minecraft.client.main.Main --username ${MCNAME:-Tester} --version 26.3 --gameDir /game --assetsDir /mc/assets --assetIndex 34 --uuid 00000000-0000-0000-0000-000000000002 --accessToken 0 --versionType release --width 1280 --height 720 --quickPlayMultiplayer 127.0.0.1:25599
