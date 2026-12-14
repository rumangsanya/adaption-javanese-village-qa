import json, statistics, pathlib
base = pathlib.Path(__file__).parent
rows = [json.loads(l) for l in open(base / 'seed.jsonl')]
assert all(set(r) >= {'instruction', 'response'} and len(r['instruction']) > 10 and len(r['response']) > 40 for r in rows)
hold = [json.loads(l) for l in open(base / 'holdout.jsonl')]
assert len(hold) == 10 and all(h['instruction'] not in {r['instruction'] for r in rows} for h in hold)
print(f"seed OK: {len(rows)} pasang, instruksi unik {len({r['instruction'] for r in rows})}, rata2 respons {statistics.mean(len(r['response'].split()) for r in rows):.1f} kata; holdout OK: {len(hold)} pertanyaan, 0 tumpang seed")
