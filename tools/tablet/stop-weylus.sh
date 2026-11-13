#!/bin/bash
# Stop Weylus started by start-weylus.sh.
pkill -f "weylus.*--no-gui" && echo stopped || echo "not running"
