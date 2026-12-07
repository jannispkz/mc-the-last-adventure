docker ps -q -f name=mcshot | xargs -r docker stop -t 2 >/dev/null; sleep 2
tmux send-keys -t =mcmap-client: "$S/tools/client.sh" Enter
for i in $(seq 100); do sleep 2; tail -n 40 $S/server/logs/latest.log | grep -q 'Tester joined the game' && break; done; sleep 8; echo joined
