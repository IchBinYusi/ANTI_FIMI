"""Prepare and launch the attached project on macOS, without a local LLM."""
from __future__ import annotations
import argparse
import hashlib
from pathlib import Path
import sys

PROJECT = Path(__file__).resolve().parent
sys.path.insert(0, str(PROJECT / 'veil-crawler'))
import launcher_utils as tools
import run_connected


def ensure_dashboard(npm):
    dashboard = PROJECT / 'fimi-dashboard'
    tools.RUNTIME.mkdir(parents=True, exist_ok=True)
    digest = hashlib.sha256((dashboard / 'package-lock.json').read_bytes()).hexdigest()
    marker = tools.RUNTIME / 'dashboard-dependencies.txt'
    ready = all((dashboard / name).is_file() for name in (
        'node_modules/vite/bin/vite.js', 'node_modules/typescript/bin/tsc',
        'node_modules/react/package.json', 'node_modules/@vitejs/plugin-react/package.json'))
    if not ready or not marker.exists() or marker.read_text() != digest:
        print('사건관측실의 웹 구성요소를 준비합니다. 첫 설치에는 인터넷이 필요합니다.', flush=True)
        tools.run_checked([*npm, 'ci', '--cache', tools.RUNTIME / 'npm-cache', '--no-audit', '--no-fund'], dashboard)
        marker.write_text(digest)
    files = [dashboard / 'package.json', dashboard / 'package-lock.json', dashboard / 'index.html']
    files += sorted(dashboard.glob('tsconfig*.json'))
    files += [dashboard / name for name in ('vite.config.ts', 'postcss.config.js', 'tailwind.config.js')]
    files += sorted(p for folder in ('src', 'public') for p in (dashboard / folder).rglob('*') if p.is_file())
    hasher = hashlib.sha256()
    for path in files:
        hasher.update(str(path.relative_to(dashboard)).encode()); hasher.update(path.read_bytes())
    fingerprint = hasher.hexdigest()
    marker = tools.RUNTIME / 'dashboard-build.txt'
    if not (dashboard / 'dist/index.html').is_file() or not marker.exists() or marker.read_text() != fingerprint:
        print('사건관측실 화면을 빌드합니다.', flush=True)
        tools.run_checked([*npm, 'run', 'build'], dashboard)
        marker.write_text(fingerprint)


def prepare():
    if sys.version_info < (3, 10):
        raise tools.LaunchError('Python 3.10 이상이 필요합니다. Python 3.12로 실행하면 됩니다.')
    with tools.launch_lock('mac-prepare'):
        print('[1/3] Python 수집 환경 준비', flush=True)
        tools.ensure_python()
        print('[2/3] VEIL 사이트 준비', flush=True)
        _, npm = tools.ensure_node(); tools.ensure_build(npm)
        print('[3/3] 사건관측실 준비', flush=True)
        ensure_dashboard(npm)
    print('맥 실행 환경 준비 완료 · 로컬 모델은 사용하지 않습니다.', flush=True)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stop', action='store_true')
    parser.add_argument('--prepare-only', action='store_true')
    parser.add_argument('--no-browser', action='store_true')
    parser.add_argument('--no-pause', action='store_true')
    parser.add_argument('--site-port', type=int, default=5180)
    parser.add_argument('--engine-port', type=int, default=8788)
    args = parser.parse_args(argv)
    if args.stop:
        # Stop works even when dependencies or built screens are missing.
        return run_connected.main(['--stop', '--no-pause'])
    try:
        prepare()
        if args.prepare_only:return 0
        options=['--d4d', str(PROJECT), '--site-port', str(args.site_port),
                 '--engine-port', str(args.engine_port), '--no-pause']
        if args.no_browser:options.append('--no-browser')
        return run_connected.main(options)
    except (tools.LaunchError, OSError, ValueError) as error:
        print(f'맥 실행 안내: {error}', flush=True); return 1
    except KeyboardInterrupt:
        print('\n환경 준비를 중지했습니다.', flush=True); return 0


if __name__ == '__main__':
    raise SystemExit(tools.finish(main()))
