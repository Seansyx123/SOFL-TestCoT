#!/usr/bin/env bash
set -e
DS=$1
CFG=${2:-configs/gpt_openai.yaml}
SEED=${3:-42}
OUT=results/${DS}_seed${SEED}.jsonl
python -m src.generate --dataset $DS --config $CFG --seed $SEED --out $OUT
python -m src.eval_passk $OUT | tee results/${DS}_seed${SEED}.log
