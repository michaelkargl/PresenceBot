#!/bin/bash

# Odroid is running on an older Kernel version incompatible with apparmor
# Leaving it installed leads to docker startup errors
# # https://www.linuxquestions.org/questions/linux-security-4/how-to-either-disable-or-fix-apparmor-4175685312/

# => [messenger-api:latest 1/5] FROM docker.io/library/python:3@sha256:a487658b37559c499868  0.1s
#  => => resolve docker.io/library/python:3@sha256:a487658b37559c499868dd4bdcdc6b18ed25cbfb5  0.1s
#  => [messenger-api:latest internal] load build context                                      0.1s
#  => => transferring context: 1.22kB                                                         0.0s
#  => CACHED [messenger-api:latest 2/5] WORKDIR /usr/src/app                                  0.0s
#  => CACHED [messenger-api:latest 3/5] COPY requirements.txt ./                              0.0s
#  => CANCELED [messenger-api:latest 4/5] RUN pip install --no-cache-dir -r requirements.txt  1.8s
# ------                                                                                           
#  > [presence-api:latest 4/5] RUN pip install --no-cache-dir -r requirements.txt:                 
# #12 2.099 container_linux.go:380: starting container process caused: process_linux.go:545: container init caused: apply apparmor profile: apparmor failed to apply profile: write /proc/self/attr/exec: no such file or directory
# ------
# failed to solve: rpc error: code = Unknown desc = executor failed running [/bin/sh -c pip install --no-cache-dir -r requirements.txt]: exit code: 1

systemctl stop apparmor
systemctl disable apparmor
apt remove --assume-yes --purge apparmor

echo
echo "A reboot is necessary to finalize the changes."
echo