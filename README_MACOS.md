# macOS 실행 안내

첨부된 ANTI_FIMI-main.zip을 기반으로 만든 맥 실행판입니다. 기존 엔진·자료 구조·Excel 운용표·시나리오를 유지했습니다. 이전 별도 프로젝트의 고속 크롤러 코드를 덮어쓴 패키지는 아닙니다.

## 실행

1. 압축을 풀고 `ANTI_FIMI-mac` 폴더를 원하는 위치에 둡니다. 하위 폴더 구조를 유지하세요.
2. `START_ANTI_FIMI.command`를 더블클릭합니다.
3. 처음 실행하면 수집용 가상환경과 라이브러리를 설치하고 두 웹 화면을 빌드합니다. 첫 설치에는 인터넷이 필요합니다. 준비 이후 소스를 수정하지 않은 일반 실행은 설치·빌드를 재사용합니다.
4. VEIL 사이트와 사건관측실이 열립니다. 사이트에서 시나리오를 시작하세요.
5. 종료는 `STOP_ANTI_FIMI.command` 또는 실행 터미널의 Ctrl+C입니다. 이 실행기가 시작한 프로세스만 종료합니다.

필요한 프로그램: Python 3.10 이상(이 패키지는 Python 3.12로 검증), Node.js 22.13 이상과 npm. 로컬 모델·Ollama·Torch는 기본 실행에 필요하지 않습니다. Apple Silicon과 Intel Mac의 Homebrew 경로를 모두 확인하도록 구성했습니다. 실제 실행 검증은 이 작업에 사용한 Mac 환경에서 수행했습니다.

기본 주소:

- VEIL: `http://127.0.0.1:5180/`
- 사건관측실: `http://127.0.0.1:8788/`

다른 프로그램이 포트를 사용하면 종료시키지 않고 안내합니다. 터미널에서 해당 프로젝트 폴더로 이동한 뒤 다른 포트를 지정할 수 있습니다.

```sh
python3 start_macos.py --site-port 5190 --engine-port 8791
```

`.command`를 실행할 수 없으면 터미널에서 프로젝트 폴더로 이동해 다음처럼 실행합니다.

```sh
chmod +x START_ANTI_FIMI.command STOP_ANTI_FIMI.command SETUP_MAC.command
./START_ANTI_FIMI.command
```

또는 `python3 start_macos.py`를 사용할 수 있습니다. 별도 Python 경로가 필요하면 `ANTI_FIMI_PYTHON` 환경 변수에 실행 파일의 경로를 지정합니다. `.command`는 Python 3.12를 우선 확인하고 사용 가능한 Python 3.10 이상을 선택합니다.

## 환경 준비와 선택 기능

- `SETUP_MAC.command`: 설치·빌드만 진행하며 서버와 시나리오는 시작하지 않습니다.
- `python3 start_macos.py --prepare-only --no-pause`: 터미널에서 환경 준비만 실행합니다.
- 이미지 C2PA 검증이 필요하면 준비 완료 후 해당 가상환경에 선택 설치합니다. 설치 후 서버를 종료하고 다시 실행합니다.

```sh
./veil-crawler/crawler/.venv/bin/python -m pip install c2pa-python==0.38.0
```

C2PA 미설치 시 기본 분석은 계속 동작하고 이미지 검증 화면에는 사용 불가 안내가 표시됩니다. C2PA는 딥페이크 탐지기나 내용의 진위 판정기가 아닙니다.

## 맥 호환 수정

- Windows `.cmd`와 별도로 더블클릭 가능한 맥 실행·종료·환경 준비 파일을 추가했습니다.
- Finder에서 실행할 때 제한되는 PATH에 Apple Silicon `/opt/homebrew/bin`과 Intel `/usr/local/bin`을 추가했습니다.
- 원래 빠져 있던 사건관측실 사전 빌드를 자동 준비 단계에 포함했습니다.
- 가상환경의 실제 Python 버전·기본 설치 경로·아키텍처를 대조합니다. 기존 가상환경의 `home=.../bin`과 설치 루트를 단순 비교해 매 실행마다 재설치하던 문제를 수정했습니다.
- Mac에서 가상환경의 Python 심볼릭 링크를 원본 실행 파일로 바꿔 실행하지 않도록 수정했습니다.
- Mac에서는 수집기와 엔진이 같은 가상환경을 사용합니다. 선택 SDK도 이 환경에 설치합니다.
- Windows Job Object는 유지하고, Mac에서는 전용 프로세스 그룹으로 하위 Node 서버·수집기를 함께 종료합니다. SIGTERM·SIGHUP에서도 정리하도록 변경했습니다.
- 압축에는 Mac에서 빌드한 두 화면이 포함됩니다. 다른 컴퓨터의 `node_modules`와 `.venv`, 실행 기록·DB·캐시는 포함하지 않습니다. `.DS_Store`, `__MACOSX`, `._` 메타데이터도 제외했습니다.

이 원본 버전의 기본 엔진은 의미 군집보다 자료 묶음·반복 행동 분석을 중심으로 합니다. 기존 운용표와 API 기능을 유지했으며, 별도의 모델을 자동 설치하지 않습니다.

## 기록 위치

- 통합 실행 로그: `veil-crawler/runtime/connected-web.log`, `connected-engine.log`
- 사이트 실행 로그: `veil-crawler/runtime/web.log`
- 분석 DB와 시연별 수집 기록: `ANTI_FIMI_DEMO_DATA/`
- 프로젝트를 옮기면 새 경로를 기준으로 실행합니다. 같은 폴더의 사이트만 재사용합니다.

## 점검 결과

- Apple Silicon Mac에서 두 화면 빌드와 임시 포트의 통합 시작·종료를 확인했습니다.
- 사이트와 사건관측실의 응답, 수집기의 준비 완료 및 실행 상태를 확인했습니다. 종료 후 관련 프로세스 5개와 임시 포트가 모두 정리됐고, 기존 가상환경을 재생성 없이 재사용했습니다.
- 백엔드 199개, 실행기 11개, 수집기 34개, 사이트 53개, 대시보드 11개 검사를 통과했습니다. Windows 전용 실행기 검사 1개와 수집기 검사 3개는 건너뛰었습니다.
- 이번 통합 점검은 실행과 종료 범위입니다. 시나리오를 대량 실행하는 성능 검사는 포함하지 않았습니다.
