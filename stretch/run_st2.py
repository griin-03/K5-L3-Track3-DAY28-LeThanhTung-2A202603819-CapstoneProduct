"""Đánh giá ST2 có cặp bằng harness gốc; không sửa tay tệp results."""
from pathlib import Path
import hashlib
import json

from logix.gen import canonical_sha, load_slice
from logix.harness import load_parts, run_slice
from starter.attribution import failure_table
from starter.compare import compare_runs
from starter.full_chain import summarize_runs


def main():
    root = Path(__file__).resolve().parents[1]
    meta = json.loads((root / 'stretch/pre_st2/source.json').read_text())
    for name, digest in meta['sha256'].items():
        assert hashlib.sha256((root / 'stretch/pre_st2' / name).read_bytes()).hexdigest() == digest
    pack = load_slice(root / 'data/my_slice')
    sha = canonical_sha({k: pack[k] for k in ('world', 'cases', 'manifest')})
    frozen = (root / 'data/my_slice/manifest.sha256').read_text().strip()
    assert sha == frozen
    before = run_slice(pack, load_parts('stretch.pre_st2'))
    after = run_slice(pack, load_parts('product'))
    b, a = summarize_runs(before), summarize_runs(after)
    result = {'manifest_sha256': sha, 'reference_commit': meta['commit'],
              'before': b, 'after': a, 'labels_before': failure_table(before),
              'labels_after': failure_table(after), 'comparison': compare_runs(b, a, sha, sha, frozen)}
    (root / 'results/stretch_st2.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({k: result[k] for k in ('labels_before', 'labels_after', 'comparison')}, ensure_ascii=False))


if __name__ == '__main__':
    main()
