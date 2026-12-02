# Marrigold Hotels training pack

Marrigold Hotels UK Ltd manages and franchises 32 hotels across the UK and Ireland under five brands, from the luxury Goldleaf Collection to the midscale Bloom by Marrigold. It runs most hotels on behalf of third-party owners under management agreements, franchises the rest to hotel operators, and provides central reservations, revenue management, sales and the Garland Rewards loyalty programme to every hotel.

Marrigold Hotels is **fictional**: a practice environment for Microsoft 365 Copilot training. Every person,
client, supplier and figure is invented.

**Live site:** https://ashleyjkell.github.io/marrigold/ (dashboard plus a download of the full pack).

## How it's built
`spec/` holds the JSON world model, datasets and content. The builder in `tools/fictional-company` renders it into
the pack, and a GitHub Actions workflow rebuilds and publishes the site on every push.

```
pip install -r tools/fictional-company/requirements.txt
python tools/fictional-company/scripts/build_pack.py .
```

To load it into a Microsoft 365 tenant, see `M365 Provisioning/README.md` inside the pack.
