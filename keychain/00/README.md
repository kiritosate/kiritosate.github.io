# Romantic website

A lightweight static site built with HTML, CSS, and vanilla JavaScript. Site content, local asset paths, and feature switches are in [`config.js`](config.js). No editing interface or backend is included.

## Configure the site

Edit `config.js` and commit the changes. For example, change the title and subtitle in `general`:

```js
general: {
  pageTitle: 'My Favorite Person',
  subtitle: 'Every day with you is my favorite.',
  footerText: 'Made with love ❤️'
}
```

Set `anniversary.startDate` to the relationship start date using `YYYY-MM-DD`, for example `'2024-06-15'`. Set `anniversary.enabled` to `false` to hide the counter. The `showDays`, `showHours`, `showMinutes`, and `showSeconds` switches control each unit.

Edit the love letter in `letter`. Change `greeting`, `closing`, or `sender`, and add, edit, or remove strings in `paragraphs`:

```js
paragraphs: ['The first paragraph.', 'The second paragraph.']
```

To manage gallery photos, edit `gallery.photos`. Each entry has an image path, a caption, and alt text. Add entries to add photos or remove entries to remove them:

```js
{ image: 'assets/images/moment-4.jpg', caption: 'Our day out', alt: 'The two of us at the beach' }
```

Place image files in `00/assets/images/` and use paths relative to `index.html`. The default configuration uses `moment-1.jpg`, `moment-2.jpg`, and `moment-3.jpg` there.

Add or remove cards in `reasons.items`. Each card has an icon name from Font Awesome (such as `fa-heart`), a title, and a description:

```js
{ icon: 'fa-heart', title: 'You Understand Me', description: 'You always know how to make me feel seen.' }
```

Change `music.title`, `music.artist`, and `music.source` to select the displayed track and audio file. Put the audio file under `00/assets/music/` and use a relative path such as `'assets/music/our-song.mp3'`. Set `music.loop` to `false` to stop repeat playback. Autoplay is off by default; browsers can block it, so visitors can start playback using the play button.

Set a section's `enabled` property to `false` to hide it. This applies to `anniversary`, `letter`, `gallery`, `secretNote`, `reasons`, and `music`. In `effects`, use `floatingHearts`, `heartBurst`, and `envelopeAnimation` to control the corresponding effects. `heartCount` sets the floating heart count (capped at 200).

## Run locally

Open `index.html` in a modern browser. If the browser restricts local audio, serve the folder with any simple static file server or test the published GitHub Pages site.

## Deploy with GitHub Pages

Commit and push the site files to a GitHub repository. In the repository, open **Settings → Pages**, select the branch and folder containing this `index.html` (for this project that is `00/`, or move/copy its contents to the repository root if desired), and save. GitHub Pages will publish the static site. Keep the asset paths relative so they work under the repository URL.
