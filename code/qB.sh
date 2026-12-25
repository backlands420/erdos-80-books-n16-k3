#!/bin/bash
# runs a queue of cases, one at a time: args are "k E D" triples separated by commas
IFS=',' read -ra Q <<< "$1"; for c in "${Q[@]}"; do ./runBD.sh 16 $c; done
