# ANTI_FIMI

ANTI_FIMI is a local research prototype for investigating foreign information manipulation and interference (FIMI). It collects synthetic posts from the VEIL simulator and helps reviewers follow how stories spread, which accounts repeatedly share the same material, and which posts support each observation.

This repository preserves the hackathon team's macOS-ready baseline. The core analysis uses rules and runs locally. After dependencies are installed, the synthetic demo works without an external AI service.

[Original Korean README](https://github.com/IchBinYusi/ANTI_FIMI/blob/ed38e879cd1cf1967b6837aa7c585b2b9766298c/README.md)

## What the demo shows

- **Collect and group posts.** Store the text, account, timestamp, and references for each observed post. Group related material by topic, shared URL, matching text, or quote and repost relationships.
- **Trace spread and coordinated sharing.** Inspect repeated shared links and propagation paths. Open the underlying posts for each lead and see where an original source fell outside the collection.
- **Review evidence.** Match observations with review steps from the included workbook. An optional C2PA integration can inspect signed image provenance metadata.

VEIL includes synthetic scenarios covering a complex wartime crisis, a disaster relief rumor, and coordinated sharing patterns. The simulator provides a controlled source of posts for the collector and the dashboard.

## Run locally

**macOS:** Python 3.10 or later, Node.js 22.13 or later, and npm. The archived setup was tested on an Apple Silicon Mac with Python 3.12.

```sh
python3 start_macos.py
```

You can also open `START_ANTI_FIMI.command`. The first launch installs dependencies and builds the two web interfaces, so it needs internet access.

1. Open the **VEIL simulator** at <http://127.0.0.1:5180/> and start a scenario.
2. Open the **monitoring dashboard** at <http://127.0.0.1:8788/> and follow the incoming posts, topics, and evidence links.
3. Stop the demo with Ctrl+C or `STOP_ANTI_FIMI.command`.

See the [macOS guide](README_MACOS.md) for setup and port options, or the [Windows guide](README_WINDOWS_CONNECTED.md) for the Windows launcher.

## How it works

```text
VEIL simulator → HTML collector → Python API and SQLite → React dashboard
```

| Component | Role |
| --- | --- |
| [Analysis engine](ANTI_FIMI/README.md) | Stores posts, groups issues, identifies review leads, and exposes the API |
| [Collector](veil-crawler/crawler/README.md) | Collects posts and queues data for retry if delivery fails |
| `veil-crawler/veil-social/` | Generates synthetic scenarios and serves the VEIL interface |
| `fimi-dashboard/` | Displays timelines, account relationships, and the evidence behind each lead |

## Verification and limits

The archived macOS verification covered the backend, collector, simulator, dashboard, and launcher. An integrated run confirmed that the services connected and stopped cleanly. See the [build record](MACOS_BUILD_INFO.json) for the recorded results.

A propagation graph reflects only posts the collector observed. Repeated sharing is a lead for review, and source attribution and coordination require independent evidence. The prototype has not been evaluated for accuracy or throughput on real-world datasets.
