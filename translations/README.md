# W3MP translations

W3MP is in 18 languages. Pick yours below and follow the [contribution guide](CONTRIBUTING.md). A correction of a single word is welcome.

## What is here

The mod shows its texts in the text language of the game. A correction here reaches the players with the next version. A text without a translation is shown in English.

We write `en.json` and `pl.json` from the code of the mod. Corrections are welcome there too, we move them into the code.

When you review a language, check the names, the difficulty settings and the wording in context.

| File | What it is |
| --- | --- |
| `locales/*.json` | The texts of every language. A text has the same key in all of them, for example `SEARCH_CLEAR` |
| `locales/en.json` | The English texts. Look here what a key stands for |
| `characters.json` | The signs the fonts of the game have for each language |
| `validate.py` | The check of the files |

## Choose a language

Filenames use the game's PC text codes.

| Language | Native name | File | Status |
| --- | --- | --- | --- |
| English | English | [en.json](locales/en.json) | Reviewed |
| Polish | Polski | [pl.json](locales/pl.json) | Reviewed |
| Arabic | العربية | [ar.json](locales/ar.json) | Needs review |
| Chinese (Simplified) | 简体中文 | [cn.json](locales/cn.json) | Needs review |
| Chinese (Traditional) | 繁體中文 | [zh.json](locales/zh.json) | Needs review |
| Czech | Čeština | [cz.json](locales/cz.json) | Needs review |
| French | Français | [fr.json](locales/fr.json) | Needs review |
| German | Deutsch | [de.json](locales/de.json) | Needs review |
| Hungarian | Magyar | [hu.json](locales/hu.json) | Needs review |
| Italian | Italiano | [it.json](locales/it.json) | Needs review |
| Japanese | 日本語 | [jp.json](locales/jp.json) | Needs review |
| Korean | 한국어 | [kr.json](locales/kr.json) | Needs review |
| Portuguese (Brazil) | Português do Brasil | [br.json](locales/br.json) | Needs review |
| Russian | Русский | [ru.json](locales/ru.json) | Needs review |
| Spanish (Spain) | Español de España | [es.json](locales/es.json) | Needs review |
| Spanish (Latin America) | Español de Latinoamérica | [esmx.json](locales/esmx.json) | Needs review |
| Turkish | Türkçe | [tr.json](locales/tr.json) | Needs review |
| Ukrainian | Українська | [ua.json](locales/ua.json) | Needs review |

## Check your changes

Run `python validate.py` from this directory with Python 3.9 or newer. No packages or game installation are needed.

The check catches broken fields and line breaks, dashes, changed technical names and signs that the game's font cannot draw. It cannot assess grammar.
