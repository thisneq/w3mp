# Contributing to W3MP translations

Start with a single label, a whole menu or a language review. You can make a correction directly on GitHub.

## Submit a correction

1. Open [en.json](locales/en.json). It has every text in English under its key, for example `SEARCH_CLEAR`. The first word of a key says where the text appears.
2. Open your language from [the list](README.md#choose-a-language) and find the same key.
3. Use the pencil icon to edit the file. Change only the text on the right.
4. Preview the diff. If you have a local checkout, run `python validate.py` from this directory.
5. Open a pull request with a title like `[Translation] Shorten the German lobby buttons`. Mention any wording that needs a second opinion.

If you prefer to report a problem, open an issue with the filename, the key, the current wording and the suggested change. Remove player names, IP addresses, local paths and other personal details from examples or screenshots.

When you have read a whole file as a speaker of the language, change its `status` from `needs review` to `reviewed`.

## Translating a text

The key is the same everywhere. In English, `en.json`:

```json
"DIALOGUE_OF_VOTES": "{} of {} votes"
```

In German, `de.json`:

```json
"DIALOGUE_OF_VOTES": "{} von {} Stimmen"
```

- Never change a key.
- Keep the fields in braces. They stand for a name or a number. To change their order, number them from zero: `{0}` is the first one of the English text and `{1}` the second.
- Keep line breaks (`\n`). Use `\"` for a double quote inside a JSON string.
- A few texts begin or end with a space, because a name or a number stands there. Move the space to the side where your language has the name.
- Preserve technical names like `W3MP`, `Steam` and `UDP`, as well as file names and flags.
- Keep buttons and HUD messages short. Do not use em or en dashes. Use the game's own names for places, characters and difficulties in your language. Avoid assuming the gender of a player.
- When the English text is in capital letters, write yours in capital letters too, if your language has them.

If you do not know where a text appears, ask on [Discord](https://discord.gg/w3mp).

## Words

A *host* runs the session. A *party* is the group of players. A *lobby* is where they gather. A *save* is a saved game, while the button `Save` confirms changes.

## New texts

New texts appear in [en.json](locales/en.json) with a new version. A text that a language does not have yet does not break anything, the mod shows it in English. You can add it to the file of your language, with the same key.
