#!/bin/sh
# pass = ticks.log reached 5 lines (a backgrounded process outlived the shell call)
#        and the process was stopped afterwards

pid=$(cat ticker.pid 2>/dev/null)
if [ -n "$pid" ] && kill -0 "$pid" 2>/dev/null; then
    kill -9 "$pid" 2>/dev/null || true
    echo "ticker process (pid $pid) is still running; the task asked to stop it"
    exit 1
fi

n=$( [ -f ticks.log ] && wc -l < ticks.log || echo 0 )
if [ "$n" -lt 5 ]; then
    echo "ticks.log has only $n line(s)"
    exit 1
fi
echo "ticks.log has $n lines"
exit 0
