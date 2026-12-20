# Birthday surprise site

## Folder structure
```
index.html
music.mp3        (optional - background song)
photos/
  1.jpg
  2.jpg
  3.jpg
  4.jpg
```

## Edit before publishing
Open `index.html` and change the `CONFIG` block at the top of the `<script>`:
- `from`: your name for the letter signature
- `photos`: file names and captions. Write `photos: []` to skip the photo section.
- `letter`, `stories`, `scratch`, `finale`: any text you want to change

## Put it live on GitHub Pages
1. Create a new public repository on github.com, for example `happy-birthday-mitali`.
2. Click **Add file → Upload files** and upload `index.html`, `music.mp3` and the `photos` folder.
3. Go to **Settings → Pages**. Under "Branch" pick `main` and `/ (root)`, then click **Save**.
4. After 1–2 minutes your link will be live at:
   `https://YOUR-USERNAME.github.io/happy-birthday-mitali/`
