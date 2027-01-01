# Spotify

See what's playing, pick a song and choose which speaker it plays on.

**Adds:** a widget, and the song on the night screen.

## Before you start

- **You need Spotify Premium.** Spotify doesn't let apps like this one use a free account.
- **You need your own Spotify developer app.** It's free and takes about five minutes. Spotify only lets a personal app
  be used by its owner and up to 5 people they add, so everyone sets up their own.

## Set it up

1. Go to [developer.spotify.com/dashboard](https://developer.spotify.com/dashboard), sign in with your Premium account
   and choose **Create app**.
2. Give it any name and description.
3. Under **Redirect URI**, add these two, exactly like this:
   - `http://127.0.0.1:8888/callback`
   - `deskdash://spotify-callback`
4. Accept Spotify's terms and save.
5. Copy the **Client ID**. You don't need the client secret: never type it anywhere in GridWork.
6. On the tablet, add the plugin in **Settings > Plugins**, open **Spotify** and paste the Client ID.
7. Tap **Save & restart**, open the same page again and tap **Connect**. Log in, press **Agree**, then press Home.

### To play on the tablet itself

This part is optional. Playing on your phone, PC or speakers works without it.

1. Install the Spotify app on the tablet and sign in to it.
2. In your Spotify developer app, edit the app details and add an Android package: the name `com.deskdash` and the
   SHA-1 fingerprint of the GridWork app:
   `27:65:28:C9:52:7E:9A:82:39:4B:73:34:C5:D4:97:5A:B5:9C:51:4B`

## If something doesn't work

- **"Open Spotify on your phone, PC or tablet first":** Spotify only lists devices where it's open.
- **"Spotify Premium is needed":** the account you logged in with has no Premium.
- **Someone else's account can't log in:** add them under **User Management** in your Spotify developer app.
- Spotify hides the songs inside its own playlists from personal apps. Playing them still works.

## Privacy

The tablet talks straight to Spotify. Your login stays on the tablet, and deleting the plugin deletes it. To cut the
connection on Spotify's side too, remove the app under **Apps** in your Spotify account settings.

Not made by or connected to Spotify. Spotify can change its rules for personal apps at any time.

## What's new

### 1.2.0

- Sleep timer: tap the moon in the player and pick a time or "end of this song". The music fades out and pauses, and the
  volume goes back to what it was.
- New buttons for Quick routines: "Play music", "Pause music", "Music off in 15, 30, 45, 60 or 90 min" and
  "Cancel music timer". A "Music off" button counts down while its timer runs; tap it for one more minute or to stop.
- Needs GridWork 1.5.

### 1.1.1

- Connecting your account now asks for the Settings unlock.
- Signing out also clears your searches and last song.
- An odd answer from Spotify can no longer close the dashboard.

### 1.1.0

- Plugins you allow can control your music. Each one has its own switch, off at first.

### 1.0.0

- First version.
