# GridWork plugins

The official plugins for the GridWork dashboard tablet app, each one separate: pick only the ones
you want, and install, update or remove each on its own.

## Install one

On the tablet: **Settings > Plugins**, tap **+** and pick a plugin from **From GridWork**.
It should say **Official**. If it doesn't, don't install it.

## What's here

- One folder per plugin: a README (what it does and what you need) and `plugin.zip`, the compiled plugin.
- `plugins.json`: the official plugins with their category and search words.
- `index.json`, on [GitHub Pages](https://gridworkapp.github.io/gridwork-plugins/index.json): the one file tablets
  read. An Action makes it every 6 hours and after each release, from the plugins here and every public
  repository with the topic `gridwork-plugin`.
- Releases: one per plugin version, tagged like `weather-v1.0.0`, with `plugin.zip` and its signature.
  The tablet only runs a plugin when the signature matches GridWork's key.

## Make your own

Start from the [GridWork plugin template](https://github.com/gridworkapp/gridwork-plugin-template).
Your plugin lives in your own repository. Give it the topic `gridwork-plugin` and it shows up on tablets,
marked **Community**, within about 6 hours of its first release. To pick a category, also add one of these topics:
`gridwork-smart-home`, `gridwork-music-tv`, `gridwork-workshop`, `gridwork-daily-life`, `gridwork-computers`.

**What's new.** List what changed in the text of your GitHub release, one `- ` line each (6 at most).
Tablets show it next to your update.

## License

MIT, see `LICENSE`.
