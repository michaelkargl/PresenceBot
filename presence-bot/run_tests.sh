#!/bin/bash

pip3 install -r requirements.txt

if ! python3 -m coverage run -m unittest discover ./tests; then
	exit $?
fi

application_files=$(python3 -m coverage report | grep -o '.*\.py')
if ! python -m flake8 $application_files; then
  echo 'This solution contains formating errors!'
  # exit $?
fi

python3 -m coverage report
python -m coverage html
