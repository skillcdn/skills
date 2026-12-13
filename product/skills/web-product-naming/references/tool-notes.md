# Tool notes: what stores' searches, search tools and registers did

What the tools did in runs that the workflow does not say, by topic, in the order a run meets them. A fact about one site names it with the day it was checked: it is a sign of what to test on the store at hand, with the control, and not a rule for every store.

## A store's search route

- A store's search page may answer a plain request with its results in the page, and may take the language and the country as parameters of its address; open the page in a browser, change its language and country with its own controls, and read the address it then has (Steam's search page did both, checked 2026-12-13).
- An app store may document a search API that takes the term, the country of the storefront and the kind of result, and state a limit on calls a minute (Apple's Search API, about twenty a minute by its own documentation, checked 2026-12-13).
- A store's `robots.txt` may ask every agent to keep off its search path while the page itself answers a plain request (Google Play, checked 2026-12-13); another's leaves the search path open (Steam, checked 2026-12-13). A host that documents a search API may list the API's own path in `robots.txt` too: for an API, its documentation and terms are what is read.
- A store's rules for a title are on its help pages for sellers, found by a web search for the store's name with "title" or "app name" and "guidelines"; such pages often render by script and return nothing to a fetch tool.
- An address for a store's search or a register that is written from memory can be gone: one returned no such host. Reach each by a web search for its name, or from the site's own first page.

## What a store's search matches

- A title that a store shows in a market's script was found only with the search set to that language: a Korean title stood first with the language set to Korean and brought no rows in English (Steam, checked 2026-12-13). In another store, the same query found the product in both storefronts, each showing the name in its own form (the App Store, checked 2026-12-13). The control shows which the store at hand does.
- A joined spelling did not find the spaced title, and a spaced query did not find the joined name (Steam and the App Store, checked 2026-12-13).
- A phrase no title held still brought a full page of products matched on other text; a coined word brought an empty page; a query of Chinese characters brought titles that share one character with it (Steam, checked 2026-12-13).
- A store's search lists products announced and not yet released, with "coming soon" or a quarter in place of a date (Steam, checked 2026-12-13). A store that lists only what is on sale shows nothing of an announced product: the web check is what meets it.
- The exact name, where a product holds it, stood first.

## What a name's other forms turned up

- A coined word with no same name in its own spelling was, written by sound in Hangul, the Korean name of an existing brand of another kind spelled with one letter less; a market's own search engine showed it on its first results. The Hangul spelling is a cheap test for sound-alikes of a Latin spelling.
- The same coined word was the name of an app of another kind in an app store, which neither the store it would sell in nor the web check showed: the second store is where it stood.
- A spelling by sound of two plain English words read, in the market's own search engine, as another English word that shares the spelling, and the results were that word's.
- A form by meaning that took the dictionary's first word named a neighbouring trade, not the product's.

## A web search tool

- A search tool answered a quoted coined word with pages for words one letter away and a summary that said nothing was found: the links are the result, and "nothing found" in a summary is not a grade.
- A search tool run for a bare name returned trademark records of a sound-alike from sites that copy registers: a lead for the brief, with the address.
- Search engines' results pages answered a headless browser with a check or an empty list, and a plain request with a redirect, where a market's own search engine answered a plain request with a readable page (three engines against one, checked 2026-12-13). Where an engine's page cannot be read, the search tool's result stands for the web in that language, said so.

## A domain lookup

- A lookup of a registered name returned its record with the registration date, an unregistered one a 404, and one registry's answer did not come within twenty seconds: try once more, then write "not answered".

## A register's search

- The Global Brand Database's brand-name search loaded in a headless browser with no sign-in and no check, and wrote each search into its address (checked 2026-12-13).
- Its strategies as the page named them: embedded, the default; match exact expression; fuzzy; phonetic; stemming. The exact expression for a three-word name returned nothing where the default returned every mark holding one of the words; the phonetic search of a coined word returned marks spelled with other letters for the same sound, some in a class of software (checked 2026-12-13).
- Results take several seconds to arrive after the page says it is loading: wait for the count line before reading.
