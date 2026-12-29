# Aeri All-in-One

**Your music mixed like a DJ set, with your desktop and your lamps in the colours of the cover.** Three Windows programs in one download.

![Drawn scene: desktop, player and lamps change to the next song's colours together](docs/all-in-one.gif)

| | What it does |
| --- | --- |
| **[Aeri Automix](https://github.com/dominikca32-maker/aeri-automix)** | Plays YouTube Music and mixes each song into the next, on the beat where the tempos fit. An unofficial version of [Aeri](https://github.com/grapedjuice/aeri). |
| **[Aeri Wallpaper](https://github.com/dominikca32-maker/aeri-wallpaper)** | Puts the cover's colours and bars that move to the music behind your desktop icons. |
| **[Aeri Room Ambience](https://github.com/dominikca32-maker/aeri-room-ambience)** | Gives your lamps the cover's colours: Home Assistant, Nanoleaf and Magic Home. |

When two songs are mixed, the desktop and the lamps change over at the same pace.

| In the player | On the desktop | On the lamps |
| :---: | :---: | :---: |
| ![The next cover moves to the front](docs/transition.webp) | ![The background changes to the next song's colours](docs/wallpaper-transition.gif) | ![The lamps glide to the next song's colours](docs/lamps-transition.gif) |

## Start

1. Download the ZIP from [Releases](https://github.com/dominikca32-maker/aeri-all-in-one/releases) and unzip it into a folder of its own. There is no installer. The programs are not signed, so Windows may warn about them the first time.
2. Run `Start all.cmd`. It starts all three together. If you want them in the Start menu, run `Add to Start menu.cmd` once. The entry is called **Aeri All in One**.
3. Play a song in Aeri. To get your own library, sign in under **Settings › Account**.
4. **Desktop:** nothing to set up. Its menu is the bars symbol beside the clock.
5. **Lamps:** click the lamp symbol beside the clock, choose **Find lamps** and tick yours.
6. **DJ mixes:** Automix is already on in this package, and so is **Short mix**: it plays about a minute of each song. To hear songs in full, click the disc symbol in Aeri's player bar and switch **Short mix** off.

Use only what you like: the wallpaper and the lamps each work without the other, and you can start each program by itself.

Made and tested on Windows 11.

## The look

**On its first start, Aeri here is set up to look like in the pictures:** the bars are on, the background moves with the music, the covers change as a stack. You can change all of it in Aeri's settings, and the package never overwrites your changes.

Want the same look in an Aeri you already have? [The switches and a file to import](https://github.com/dominikca32-maker/aeri-automix#get-this-look) are in the Aeri Automix README.

## The connection between the programs

The wallpaper and the lamps get the song and cover from Aeri through a setting called **Stream Deck**. You don't need a Stream Deck for it.

**In this package it is already switched on.** In Aeri on its own it is off. It has no password: any program running on your PC can see what's playing and control Aeri through it. It can't be reached from other devices, and web pages are refused.

To switch it off: **Settings › Connections › Stream Deck** in Aeri. The wallpaper and the lamps then no longer follow the music.

## Good to know

- **Already using Aeri?** Close it before you start this one, only one of them runs at a time. The wallpaper and the lamps work with the official Aeri too, without the matching transitions. You can download them on their own.
- **Lamps:** Home Assistant needs its address and an access token. A Nanoleaf needs its power button held once. The steps are in the [Room Ambience README](https://github.com/dominikca32-maker/aeri-room-ambience#start).
- **Stopping:** close Aeri and your wallpaper is back. The lamps return to their earlier colour and brightness.
- **Your data:** the wallpaper and the lamps have no account and no server. They talk to Aeri on your PC and to your own lamps, and fetch the cover from the internet. What Aeri itself connects to is in its [privacy notes](https://github.com/grapedjuice/aeri/blob/main/PRIVACY.md).
- **Updates:** nothing updates by itself. Leave Aeri's automatic updates off: they would replace this version with the official one, without Automix. New versions are under [Releases](https://github.com/dominikca32-maker/aeri-all-in-one/releases).

## Something not working?

Report it where it belongs: [the player](https://github.com/dominikca32-maker/aeri-automix/issues), [the wallpaper](https://github.com/dominikca32-maker/aeri-wallpaper/issues) or [the lamps](https://github.com/dominikca32-maker/aeri-room-ambience/issues). If you're not sure, [ask here](https://github.com/dominikca32-maker/aeri-all-in-one/issues). Please don't report it to the official Aeri project.

## License

All three are GPL-3.0, see [LICENSE](LICENSE). The source of each is in its own repository, linked above. This is an unofficial package, not made by or connected with the developers of Aeri, YouTube, Home Assistant, Nanoleaf or Magic Home.
