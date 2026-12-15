"""Replay a real frozen-slice case, using the original checker and ticket server."""
import argparse
import json
from pathlib import Path

from logix.gen import load_slice
from logix.harness import load_parts, run_case


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case-id', required=True)
    parser.add_argument('--seed', type=int, default=11)
    parser.add_argument('--baseline', action='store_true')
    args = parser.parse_args()
    pack = load_slice(Path(__file__).resolve().parents[1] / 'data/my_slice')
    case = next((c for c in pack['cases'] if c['case_id'] == args.case_id), None)
    if case is None:
        parser.error('case_id không có trong manifest đã đóng băng')
    trace = run_case(case, pack['world'], args.seed,
                     load_parts('baseline.product_v0' if args.baseline else 'product'))
    print(json.dumps(trace, ensure_ascii=False, indent=2))
    return 0 if trace['checker']['pass'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
