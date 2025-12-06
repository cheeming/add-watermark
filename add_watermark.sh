#!/usr/bin/env bash

# To get FILE_LIST you can do something like this
# ls -rt /home/cheeming/Pictures/Sports\ Day\ Dec\ 2025/*/*.JPG > "${FILE_LIST}"

FILE_LIST="${1}"
while IFS= read -r FILE; do
    echo "${FILE}";
    python add_watermark.py "${FILE}";
done < "${FILE_LIST}"
