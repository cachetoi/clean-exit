# Clean Exit

A tiny browser extension that cleans up the tabs you opened during a browsing session — without touching the ones you started with.

## The idea

Sometimes you open your browser to do one thing and end up with 17 tabs.

When you're finished, figuring out which tabs were part of that task and which ones were already there becomes its own chore.

Clean Exit gives your browsing session a beginning and an end.

1. Click **START**
2. Browse normally
3. Open as many tabs as you need
4. Click **REVIEW** to see what you opened
5. Keep anything you still want
6. Click **CLEAN EXIT** to close the rest

Tabs that existed before you started are left alone.

## Why Clean Exit?

Most tab tools help you organize tabs after they've accumulated.

Clean Exit uses a different model:

> You just finished doing something. Put the browser back the way it was before you started.

No folders. No tagging. No tab-management dashboard.

Just start, browse, and clean up when you're done.

## Privacy

Clean Exit is local-first.

- No account
- No analytics
- No AI
- No external server
- No browsing history sent anywhere

Session information is stored locally in your browser using the extension storage API.

## Install locally

Clean Exit currently works as an unpacked Chromium extension.

### Brave

1. Clone or download this repository.
2. Run `npm install`.
3. Run `npm run build`.
4. Open `brave://extensions`.
5. Enable **Developer mode**.
6. Click **Load unpacked**.
7. Select the `dist` folder.

### Chrome

Follow the same process, but open `chrome://extensions`.

## Development

Built with:

- Vue 3
- TypeScript
- Vite
- Chrome Extensions Manifest V3

To run a production build:

```bash
npm run build