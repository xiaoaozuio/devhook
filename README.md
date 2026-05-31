# DevHook

GitHub → Slack webhook gateway.

## Quick Start

### Docker (Recommended)

```bash
cp config.example.yaml config.yaml
# 编辑 config.yaml 填入 webhook URLs
docker-compose up -d
```

### pip install

```bash
pip install devhook
devhook --config config.yaml
```

## Configuration

See `config.example.yaml` for all options.

## License

MIT
