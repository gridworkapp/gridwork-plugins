# OBS

Run OBS on your computer from the tablet: switch scenes, see the picture, watch and mute the sound, and start and stop
the stream and the recording.

**Adds:** an OBS tab, four Home widgets (Stream & record, Scenes, Audio tracks, Live feed), Quick routines buttons and a
Settings page.

**Needs:** GridWork 1.5 or newer, and OBS 30.1 or newer on a computer on the same network. Nothing has to be installed in OBS.

## Set it up

1. In OBS, open **Tools > WebSocket Server Settings**, turn on **Enable WebSocket server** and keep the password on.
2. Click **Show Connect Info**. It shows a QR code.
3. On the tablet, open **Settings > Plugins > OBS**, tap **Add a computer**, then **Scan the code**. You can also type it.
4. Tap **Test**, then **Save**. If it can't connect, check the address: a computer with several networks may show the wrong one.

## Good to know

- This first version was tried with a stand-in for OBS, not yet with a real one. Try it before you go live.
- **Tapping a scene** makes it live at once. Or pick **Preview first** in Settings: a tap gets the scene ready, and **Transition**
  sends it live, like in OBS's Studio Mode.
- Starting and stopping the stream, and stopping a recording, always ask first.
- **Stream Mute** mutes every source in OBS, for the stream and the recording. Turning it off brings back only what was on.
  Mute groups do the same for the sources you pick.
- Sound that goes from your mixer straight to the speakers isn't touched. OBS 32 and older also silences what OBS itself
  plays on the computer's speakers.
- Sound inside a stinger transition is not a source in OBS, so Stream Mute cannot mute it.
- The picture is a photo of the scene once or twice a second, without sound and without the transition.
- OBS doesn't encrypt its remote control. The password isn't sent, but someone on the same Wi-Fi could read scene names and
  pictures. Only home network and Tailscale addresses work.
- After 10 minutes without a touch the widgets rest until you tap them, but never while you stream or record.
- Other plugins, like a camera, can ask whether you are on air. They can't change anything in OBS.

## What's new

### 1.0.0
- Switch scenes with one tap, or get them ready in Preview first.
- Start and stop the stream and the recording. It always asks before the stream starts or stops.
- Sound levels for each source, Stream Mute, and your own mute groups.
- See what viewers see, on Home or on the OBS tab.
- Quick routines buttons for scenes, mutes, stream and recording.
