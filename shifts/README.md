# Shifts & Alexa

Keep the shifts you work, put them in your calendar, and let Alexa set the alarms for each one.

**Adds:** your shifts in the calendar tab, and alarms for each shift that the Goodnight plugin can set in one tap.

## What you need

- The **Calendar** plugin.
- For the alarms (optional): an **Alexa** speaker and a [Voice Monkey](https://voicemonkey.io) account. Voice Monkey lets
  the tablet start an Alexa routine. Check their site for what is free.

## Set it up

1. On the tablet: **Settings > Plugins > Shifts & Alexa**. Add each start time you work, and its alarm times.
2. In Voice Monkey, make one routine trigger device per shift and copy your token.
3. In the Alexa app, make a routine for each device that sets the same alarms.
4. Back on the tablet, enter the token, and pick the device for each shift.

Alexa sets the real alarms from its own routine. If you change an alarm on the tablet, change the routine to match.

## Privacy

- The token is saved on the tablet. When alarms are set, only the token and the device's name are sent, to Voice Monkey.
- Your shift times go into the calendar you use on the tablet.
- Deleting the plugin also deletes the token and your shifts from the tablet. Events already in your calendar stay.

## What's new

### 1.1.1

- Safer handling of answers from Voice Monkey.

### 1.1.0

- Plugins you allow can see your shifts. Each one has its own switch, off at first.

### 1.0.0

- First version.
