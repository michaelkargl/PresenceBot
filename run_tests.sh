#!/bin/bash

_projects=(
    './presence-api'
    './messenger-api'
    './presence-bot'
);

for projects in "${_projects[@]}"
do
   cd "$_projects"
   ./run_tests.sh
   cd -
done