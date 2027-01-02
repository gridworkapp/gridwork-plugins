# PTZ Camera (WIP)

**Work in progress: not finished, and still being tested on a real camera. Don't rely on it for a live service.**

Moves a PTZOptics camera to saved shots, softly, with a joystick, zoom and the camera's picture.

**Adds:** a PTZ Camera tab, a Home widget (Camera shots), a Quick routines button for each shot, and a Settings page.

**Needs:** GridWork 1.5 or newer, and a PTZOptics camera on the same network (made for the 30X G2). With the OBS plugin it knows by itself
when you are on air.

## Set it up

1. Add the plugin and open **Settings > Plugins > PTZ Camera**.
2. Type the camera's address and tap **Test**. It only asks where the camera looks; nothing moves.
3. Add the **PTZ Camera** tab. Point the camera with the joystick, then hold one of the numbers 1 to 5: the view is saved there.
   **Edit** gives it a name.
4. Tap a shot: the camera goes there, slowly at first and slowly at the end.

## Good to know

- **On air, everything moves slowly.** When OBS doesn't answer, it counts as on air. Without the OBS plugin you choose On air or Off air
  in the tab; it starts at On air every time.
- **Numbers 1 to 5** are always in the same place. Holding one that has a shot replaces it: it takes twice as long and says so. Letting go
  early does nothing. More shots (24 in all) are behind **More**; **Edit** changes which shot has which number.
- **Speed** steps Slow, Normal, Fast for the joystick and zoom. On air it stays slow, whatever it says. The joystick also goes slanted.
- **The zoom slider** springs back to the middle: up zooms in, down zooms out, farther is faster. It works together with the joystick.
- **Any touch on the joystick, zoom or Stop ends a running move.**
- **If the network fails while you hold the joystick or the zoom slider, the camera goes on** until it hears the stop or reaches its end.
  The plugin keeps trying to stop it. A move to a shot ends by itself; its zoom may go on.
- It rests after 10 minutes without a touch, but not while OBS says you are on air. A tap wakes it.
- Shots are kept on the tablet. The camera's own presets aren't changed, so its remote works as before.
- A new shot gets its Quick routines button at once, for the first four; after that when GridWork starts again.
- Other apps can't ask this plugin to move the camera.
- Live video is a test. It uses the camera's stream 2, which must be H.264.
- The sign-in is kept encrypted on the tablet and is never in a backup.

## What's new

### 0.9.0
- Work in progress: not finished, and still being tested on a real camera. Don't rely on it for a live service.
- Saved shots: one tap and the camera moves there softly. Hold 1 to 5 to save the view there.
- A joystick and a zoom slider in three speeds, autofocus and the camera's picture.
- Slow moves while OBS is on air.
- A Home widget and a Quick routines button for each shot.
