#!/bin/bash
export DISPLAY=:77 LIBGL_ALWAYS_SOFTWARE=1 HOME=/game
Xvfb :77 -screen 0 1280x720x24 +extension GLX >/dev/null 2>&1 &
sleep 1; openbox >/dev/null 2>&1 &
cd /game
CP=/mc/client.jar; while read l; do CP=$CP:/mc/libraries/$l; done < /mc/classpath.txt; CP=$CP:/mc/libraries/$(tail -1 /mc/classpath.txt)
mkdir -p /tmp/n/{java,jna,lwjgl,netty}
exec /java/bin/java -Xmx2500M --enable-native-access=ALL-UNNAMED --add-exports java.base/jdk.internal.misc=ALL-UNNAMED -Djava.library.path=/tmp/n/java -Djna.tmpdir=/tmp/n/jna -Dorg.lwjgl.system.SharedLibraryExtractPath=/tmp/n/lwjgl -Dio.netty.native.workdir=/tmp/n/netty -cp $CP net.minecraft.client.main.Main --username ${MCNAME:-Tester} --version 26.3 --gameDir /game --assetsDir /mc/assets --assetIndex 34 --uuid 00000000-0000-0000-0000-000000000001 --accessToken 0 --versionType release --width 1280 --height 720 --quickPlayMultiplayer 127.0.0.1:25599
