#!/bin/bash
# The official small-model benchmark: 100 questions (questions_v2.json), four conditions, four models.
#   A  raw schema -> SQL            C  NVIDIA Auto Ontology layer + schema -> SQL
#   E1 YAML ontology + schema -> SQL    E2 YAML ontology -> SPARQL
# Results go to results/slm-benchmark. Run it again to resume: finished answers are kept.
# One model at a time, nothing else heavy running (an earlier run was killed for low memory).
cd "$(dirname "$0")/.."
RUN=slm-benchmark
MODELS="openai/gpt-oss-20b mistralai/ministral-14b-2512 google/gemma-3-12b-it qwen/qwen3-14b"  # qwen3-14b last: the slowest

echo "questions_v2.json  $(sha256sum src/benchmark/questions_v2.json | cut -c1-16)"
echo "olist.yaml         $(sha256sum ontology/olist.yaml | cut -c1-16)"
echo "auto ontology      $(sha256sum ontology/auto_ontology/olist.auto_ontology.yaml | cut -c1-16)"
echo "git commit         $(git rev-parse --short HEAD)$(git diff --quiet HEAD -- src ontology || echo ' (uncommitted changes in src or ontology)')"
docker compose up -d postgres fuseki 2>&1 | grep -v -E "Container|orphan"

for m in $MODELS; do
  echo "=== $m $(date +%H:%M)"
  docker compose run --rm benchmark python -m src.benchmark.runner --provider openrouter --model "$m" \
    --conditions A C E1 E2 --questions questions_v2.json --run $RUN 2>&1 | grep --line-buffered -v -E "Container|orphan"
  echo "model exit ${PIPESTATUS[0]}"
done
echo "ALL DONE $(date +%H:%M)"
