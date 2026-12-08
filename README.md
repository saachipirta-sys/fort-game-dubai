# Secrets of Old Dubai: Sand Whispers

A 3D, open-canvas "build the Al Fahidi Fort" game, running inside Streamlit.

## Files

| File | What it is |
|------|------------|
| `app.py` | The Streamlit app (page styling + embeds the game) |
| `game.html` | The whole game: Three.js 3D scene, UI, weather, music |
| `requirements.txt` | Python dependency (just Streamlit) |

Keep all three in the **same folder**.

## Run it on your computer

```bash
pip install -r requirements.txt
streamlit run app.py
```

Your browser opens the game. Use a modern browser (Chrome, Edge, Firefox, Safari). An internet
connection is needed on first load to fetch Three.js and the fonts from a CDN.

## Put it online (free) with Streamlit Community Cloud

1. Create a GitHub repository and upload `app.py`, `game.html`, `requirements.txt`.
2. Go to https://share.streamlit.io, sign in with GitHub, click **New app**.
3. Pick your repository, set the main file to `app.py`, click **Deploy**.

## How to play

- **Begin the journey**, then follow the short guided tour (replay it any time with ❓ How to play).
- **The Builders' Yard** is a wooden platform in the 3D scene, to the left of the sand. Click a stone there and
  **drag it onto the open ground** (or just tap it and it places itself).
- You get **7 gates, 7 towers, 7 living blocks, 2 palm trees and 3 oases**. The counts show above each stone.
- **Walls build themselves.** Place gates, towers and living blocks close together and walls rise between them.
  The outline of the group becomes the fort, with as many sides as your pieces make. A closed outline gets a courtyard floor.
  Pieces that are too far apart stay separate. Living blocks inside the outline become buildings in the courtyard.
- Gates automatically face outward and living blocks face the courtyard. There is no turning.
- **Move** a piece by dragging it. **Drag it back onto the yard** (or press Delete) to put it away and reuse it.
- **Material**: sandstone, marble, grey stone, coral stone, mud brick.
- **Time travel**: Today, +400, +1000, +3000 years (retro filter, crumbling walls, dunes, dried oasis).
- **Sky**: sun, clouds, rain, winter, sandstorm. It changes every minute, or pick one yourself.
- **Camera**: drag sand to orbit, scroll to zoom, right-drag to pan (or use the camera buttons).
- Click **Finish & reveal the story** for the Al Fahidi Fort description and Dubai facts.

## Tweaks

Near the top of the script in `game.html`:

- `LIMITS`: how many gates, towers, living blocks, palms and oases the player gets.
- `JOIN_DIST`: how close pieces must be to join into one fort (default 13). `MAX_WALL`: longest wall (17).
- `MAX_R`: radius of the open building ground.
- `WEATHER_PERIOD`: seconds between weather changes.
- Music loudness: the slider in the top bar (default is very quiet).
- Game height: the sidebar slider in the app.
