#!/usr/bin/env bash
# TripAdvisor API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the TripAdvisor API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search "Marina Bay Sands Singapore"
#   bash examples/curl.sh profile "<place url>"               # search 结果里的 url / the url from a search result
#   bash examples/curl.sh reviews "<place url>"               # search 结果里的 url / the url from a search result
#   bash examples/curl.sh restaurants Singapore
#   bash examples/curl.sh attractions Singapore
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|profile|reviews|restaurants|attractions> <value>"}
value=${2:?"value: a place name, a city or a place url"}

case "$action" in
  search | restaurants | attractions) params="{\"keyword\":\"$value\"}" ;;
  profile | reviews)                  params="{\"url\":\"$value\"}" ;;
  *) echo "unknown action: $action (use search, profile, reviews, restaurants or attractions)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"tripadvisor\",\"action\":\"$action\",\"params\":$params}"
echo
