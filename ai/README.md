# AI connection

Lets an AI on your computer, such as Claude Code, see and use the parts of your dashboard that you allow.

**Adds:** 1 widget and a Settings page.

## What you need

- An AI program that supports **MCP** (Model Context Protocol) over HTTP
- A computer on the same home network as the tablet

## Set it up

1. Add the plugin and open **Settings > Plugins > AI connection**. **It starts switched off.** Switch it on and
   restart when the app asks.
2. Tap **Connect an AI**. The tablet shows an address to open in a browser on your computer, for 5 minutes.
3. Follow that page and tap **Allow** on the tablet. The page then shows how to add the connection to your AI.
4. Under **What an AI can use**, switch on what it may see and what it may control, for each plugin.
5. Add the **AI suggestions** widget to Home if you like. It shows what your AIs suggested and is waiting for you, newest
   first. Tap it to open them, then approve or dismiss each one.

## Keep it safe

- Nothing is shared until you switch it on, and it only answers on your home network.
- Controls you allow run right away. Suggestions wait until you approve them on the tablet. The widget itself
  never approves anything.
- It can never start a 3D print.
- The connection isn't encrypted, so only use it on a network you trust.
- Hold an AI's name to remove it. Its key stops working at once.

## What's new

### 1.2.0

- New Home widget, "AI suggestions": what your AIs suggested and is waiting for you. Tap it to open them.
- With the widget on Home or a widget tab, the gold suggestions strip stays away.
- New connections are called "gridwork" in Claude Code. The ones you already have keep working.
- Needs GridWork 1.5.

### 1.1.1

- A computer you didn't allow can't ask again until you open Connect an AI.
- Notes on your parts stay private.
- Stricter checks on incoming messages.

### 1.1.0

- An AI you allow can suggest a picture for a part. Nothing is downloaded until you tap Show picture.

### 1.0.0

- First version.
