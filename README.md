# printqueue

Read-only CUPS printer and job status viewer with structured output for local Linux systems.

## Features

- Shows configured CUPS printers and their status
- Lists queued print jobs with queue, job ID and owner
- Provides JSON output for dashboards and scripts
- Does not cancel, pause or modify any job

## Usage

```bash
python3 main.py --json
```

Python 3.10+; no third-party Python packages are required. The system must have the CUPS lpstat client installed.

## Self-test

```bash
python3 main.py --self-test
```

The self-test uses synthetic fixtures and does not access or modify real devices.

## Files

- `main.py` — application and self-test.
- `assets/flow.svg` — animated project mark.
- `LICENSE` — MIT.

## License

MIT. See [LICENSE](LICENSE).
