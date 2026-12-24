# My watch diary

A personal movie and series tracker. Rate what you watch, keep a month by month diary, and see your year wrapped up.

**Open it:** https://barshana24.github.io/My-Watch-Diary/

![Home page in the Elegant theme](docs/elegant.png)

*Screenshots use a made-up sample list.*

## What it does

- **Huge catalog:** about 117,000 movies and series from Bollywood, Hollywood, South Indian, Korean and world cinema
- **Six shelves:** watched, currently watching, plan to watch, on hold, dropped and rewatching
- **Your rating:** out of 10, with decimals, next to IMDb scores and MyDramaList scores for Korean dramas
- **Series tracking:** season checklists, episode counts and time left
- **Home page:** featured title, monthly calendar, watch time chart, top rated and recently completed
- **Diary:** start and finish dates, rewatches, thoughts, quotes and favourite scenes
- **Wrapped:** minutes, genres, actors and highest rated for any year
- **Picks for you:** suggestions based on your own ratings
- **Three themes:** Elegant, Dark and White, with drawings you can switch off or keep still

| Dark | White | Wrapped |
|---|---|---|
| ![Dark theme](docs/dark.png) | ![White theme](docs/white.png) | ![Wrapped page](docs/wrapped.png) |

## Your diary stays private

This repository holds the app and the title list only. What you watch, rate and write is saved in your browser. If you turn on sync, it goes to a separate private repository that you own.

## Put it online

1. Open **Settings → Pages** and set **Source** to **GitHub Actions**.
2. Open **Actions → Publish and refresh the watch diary → Run workflow**.
3. When the tick turns green, the site is live.

[SETUP.md](SETUP.md) explains sync between devices, posters and loading a backup.

## Run it on your computer

Download the repository and open `index.html`. Nothing to install.

## What is in here

| File | Purpose |
|---|---|
| `index.html` | The whole app, in plain HTML, CSS and JavaScript |
| `data/` | Titles, cast and season lists |
| `refresh.py` | Loads new titles and ratings from IMDb |
| `.github/workflows/refresh.yml` | Publishes the site, and refreshes the catalog on the 2nd of every month |
| `docs/` | Screenshots for this page |

## Credits

Information courtesy of IMDb (https://www.imdb.com). Used with permission. The title data is for personal, non-commercial use only. Korean drama scores come from a copy of MyDramaList data. Posters load from [TMDB](https://www.themoviedb.org) if you add your own key. This product uses the TMDB API but is not endorsed or certified by TMDB. It is not connected to IMDb or MyDramaList.

A personal, non-commercial project by [Barshana Chatterjee](https://github.com/Barshana24).
