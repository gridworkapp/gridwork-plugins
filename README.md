# GridWork plugins

The official plugins for the GridWork dashboard tablet app, each one separate: pick only the ones
you want, and install, update or remove each on its own.

## Install one

On the tablet: **Settings > Plugins**, tap **+** and pick a plugin from **From GridWork**.
It should say **Official**. If it doesn't, don't install it.

## What's here

- One folder per plugin: a README (what it does and what you need) and `plugin.zip`, the compiled plugin.
- `plugins.json`: the list the tablet shows. A plugin appears there once its entry has a `version`, which is
  added after that version's release is out.
- Releases: one per plugin version, tagged like `weather-v1.0.0`, with `plugin.zip` and its signature.
  The tablet only runs a plugin when the signature matches GridWork's key.

## Make your own

Start from the [GridWork plugin template](https://github.com/gridworkapp/gridwork-plugin-template).
Your plugin lives in your own repository and shows up on tablets under **Community**.

## License

MIT, see `LICENSE`.
