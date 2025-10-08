# UUID CLI

A tiny Python CLI tool to generate UUIDs from the terminal.  
Default: **UUID v4** — configurable count and version.

## Install

```bash
git clone https://github.com/yourname/uuid-cli.git
cd uuid-cli
pip install .
```

## Usage

Generate a single UUID (v4 by default):

```bash
uuid
```

Generate multiple:

```bash
uuid -c 5
```

Choose version (`1` or `4`):

```
uuid -v 1
```

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `-c`, `--count` | Number of UUIDs to generate | `1` |
| `-v`, `--version` | UUID version (`1` or `4`) | `4` |
| `-h`, `--help` | Show help | - |