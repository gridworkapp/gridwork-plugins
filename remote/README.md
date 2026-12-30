# Remote Access

Lets a phone widget see and use the parts of your dashboard that you allow, through a small computer of your own
at home, such as a Raspberry Pi. The tablet is never reachable from the internet.

**Adds:** a Settings page. It has no widget on the tablet.

## What you need

- An always-on computer on the same home network, such as a **Raspberry Pi**, with a fixed address
- A **relay** program on it: your phone talks to the relay, and the relay talks to the tablet.
  There is no ready-made relay to download yet, so for now you write your own (see "For your relay" below)
- A private way for your phone to reach that computer, such as Tailscale

## Set it up

1. Add the plugin and open **Settings > Plugins > Remote Access**. Everything starts switched off.
2. Type your Pi's address. It must be an address on your home network.
3. Tap **Make a key** and put the key in your relay's settings. It is shown only once.
4. Under **What the phone can see and do**, switch on what you want. For the calendar, also pick which calendars.
5. Switch on **Let your phone in**.

It can show your calendar, to-dos, lights and printer, and it can tick to-dos, switch lights, run Goodnight, and
pause, resume or change the speed of a print. Each needs its own plugin (Calendar, To-do, Lights, Printer, Goodnight).

## Keep it safe

- Only the address you typed is let in, and only with the key. Every other device is turned away.
- It can never start or stop a 3D print.
- **Run Goodnight** also turns your lights off, even with **Switch lights** off.
- The connection between the Pi and the tablet isn't encrypted, so only use it on a home network you trust.
- **Make a new key** stops the old one at once. Deleting the plugin removes the key and all its settings.

## For your relay

The tablet answers on port 8787. Send the key as `X-Gridwork-Relay` with every request, and `X-Gridwork: 1` with every
POST. Add a new `X-Gridwork-Tap` id for each tap, so a request sent twice acts once.

| Request | Body |
|---|---|
| `GET /status` | |
| `POST /todos/{id}/done` | `{"done": true}` |
| `POST /lights/{id}` | `{"on": true}` |
| `POST /routines/goodnight/run` | |
| `POST /printer/pause`, `POST /printer/resume` | |
| `POST /printer/speed` | `{"mode": "silent"}`, `standard`, `sport` or `ludicrous` |

## What's new

### 1.0.1

- A tap that failed can be tried again instead of looking like it worked.

### 1.0.0

- First version.
