# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## 1.5.1 — 2026-12-06

### Added

- **File → Comic information** displays the imported ComicInfo metadata for
  the open comic, including the series, issue number and description.

## 1.5.0 — 2026-12-06

### Added

- CBZ archives now read `ComicInfo.xml` for title, writers, series and issue
  number, summary, publisher, language, date, genres, tags and GTIN.

## 1.4.1 — 2026-09-19

### Fixed

- An ordinary mouse-wheel turn now moves to the next or previous CBZ/comic
  page when the current image is fitted or its scroll edge has been reached.

## 1.4.0 — 2026-09-16

### Added

- A manual *Help → Check for updates* command and an optional daily background
  check. Automatic checks are off by default, fetch only public release
  metadata from GitHub, and offer to open the release page; Lectern never
  downloads or executes an unsigned update itself.

## 1.3.2 — 2026-09-15

### Fixed

- Ctrl+mouse wheel now zooms the active text, PDF or comic view instead of
  being swallowed by the view as an ordinary scroll event.

## 1.3.1 — 2026-09-12

### Fixed

- Zoom commands and pinch gestures now actually scale CBZ/comic pages instead
  of changing the hidden text reader's font or merely switching fit modes.

## 1.3.0 — 2026-09-11

### Added

- **Touch and pen.** A finger scrolls with momentum, swipes and edge taps turn
  pages, a tap in the middle brings the toolbar back in full screen, links are
  followed on tap, and a pinch changes the font size — or zooms a PDF, or steps
  a comic through its fit modes. A long press selects a word, dragging extends
  the selection, and releasing offers highlight and copy. Lists open their
  context menu on a long press.
- A pen, arriving as tablet input, keeps selecting text exactly like the mouse,
  so on a Surface the pen highlights while the finger scrolls — no mode switch.
- Touch mode enlarges the toolbar and the list rows and adds a full-screen
  button, since a tablet has neither F11 nor Esc. It follows the presence of a
  touch screen by default and can be fixed on or off in the settings.
- Touch gestures and their thresholds were verified on real touch hardware.
- **Windows on ARM64**, native, as a portable file and as an installer. Built,
  tested and silently installed on GitHub's `windows-11-arm` runner.

### Fixed

- "Recently read" could list books in the wrong order: it sorted by the wall
  clock alone, and a clock that repeats a value or is set back — as happened
  on GitHub's ARM runner — left two books tied or reversed. The stamp is now
  kept strictly increasing whatever the clock does.

### Known limitations

- Nobody on the project owns a Windows-on-ARM machine. The ARM64 build passes
  the full test suite on GitHub's ARM runner and installs there, but it has not
  been used for reading.
- On ARM64, 7z comics compressed with Brotli do not open: the brotli library
  has no build for that platform. Every other 7z method works.

## 1.2.0 — 2026-09-10

### Changed

- **The program is now called Lectern.** "OpenReader" turned out to be taken:
  another open-source document reader has used the name since January 2025.
  The trademark registers of the EUIPO and the DPMA show no conflicting mark
  for software; the only similar EU mark, iLECTERN, covers the design and
  rental of interactive lecterns.
- Updating keeps everything. The data folder (`openreader` → `lectern`) is
  renamed on first start rather than copied; if that fails, the old folder is
  used as it is and the move is retried on the next start. Portable data
  (`openreader-data` → `lectern-data`) moves the same way, and
  `OPENREADER_DATA_DIR` is still honoured next to the new `LECTERN_DATA_DIR`.
- The Windows installer removes what the old name registered — file types,
  "Open with" entries, the default-apps entry, the old executable, its
  shortcuts — and hands the default handler for a type over to Lectern where
  OpenReader held it. CI rehearses exactly this update on every build.

### Fixed

- An update started the file-type page with the recommended set again, so
  types the user had deliberately left out were quietly re-ticked. The page
  now starts with the previous choice, and an unattended update keeps it too:
  `/ASSOC=previous` is the new default.

### Known limitations

- An installation updated from OpenReader keeps its program folder
  (`…\Programs\OpenReader`): Windows knows an installation by its AppId, not
  by its folder. Only a fresh install uses `…\Programs\Lectern`.

## 1.1.1 — 2026-09-09

### Fixed

- **The binaries carried no licence text.** Both the GPL and the LGPL ask for a
  copy of the licence to accompany the program, not merely to sit in the
  repository — and the LGPL text for Qt was not even there. The About dialog
  named both licences, which is the notice, not the copy. Every build now
  carries both texts and shows them under *Help → Licences*; the installer puts
  a second copy in `licenses\` beside the program. `tests/test_licensing.py`
  fails the build if a text goes missing or the spec stops collecting it.
- The README claimed the Qt libraries could be replaced because they lie in the
  bundle as separate files. That holds for the installed build; in the portable
  single file they are packed into the executable and replacing them means
  rebuilding. The LGPL is satisfied either way — the whole application source is
  available — but the stated reason was wrong for one of the two builds.
- The README's two copy-paste commands named `OpenReader-1.0.0-…`, while the
  release job names its files after the tag — the real file is
  `OpenReader-v1.0.0-…`. Both commands failed with "file not found" for anyone
  who followed them. A test now compares the names against the version.
- `build/make_translations.py` crashed when reporting an untranslated string
  that contained an arrow or an umlaut: the Windows console is cp1252, and the
  failure came *after* the `.ts` had been rewritten, which looks like a corrupt
  file rather than a console limitation.

### Added

- Where the unmodified Qt and PySide6 sources can be obtained, in the licence
  window and in both READMEs, as the LGPL asks.

## 1.1.0 — 2026-09-09

### Added

- **English interface.** Source strings are English now, with German shipped as
  a Qt translation; the language follows the system on first start and can be
  fixed under Settings → Reading → Language. 189 strings, and the German wording
  is the same text as before — it was moved into the translation file verbatim
  rather than written anew.
- Qt's own German translation (`qtbase_de.qm`, 220 KB) travels with the build,
  so a German window no longer mixes German menus with English "OK" and
  "Cancel" in standard dialogs.
- `build/make_translations.py` extracts, fills and compiles the translations,
  and refuses to finish unless every string actually translates at runtime.
- `tests/test_i18n.py` fails the build if a German string appears outside
  `tr()`, which is how a half-translated window gets caught.
- `tests/test_version.py` compares `version.py`, `pyproject.toml`, the release
  tag and the changelog heading. This release was first tagged without the
  version bump — the artefacts carried the new number in their file names while
  the installer registered the old one, and nothing in CI noticed.

### Fixed

- Two traps that make translations fail *silently* are now handled explicitly:
  `lupdate` writes an empty context for a plain `tr()` function, which no
  runtime lookup matches; and it re-marks entries "unfinished" whenever a source
  line moves, after which `lrelease` drops them. Either one leaves the text in
  the file and the window in English, with no error anywhere.

### Known limitations

- Command-line help (`--help`) stays English: it is printed before a
  QApplication exists, so it cannot be translated even in principle.
- Changing the language needs a restart. Qt only reads translated text when a
  widget is built, so switching in place would leave half the window in the old
  language — the dialog says so rather than pretending otherwise.

## 1.0.0 — 2026-09-09

First public release. Everything below shipped in it; the entries record how
the work actually went, including what was measured and rejected.

### Reading

- Formats: EPUB 2/3, Kindle KF7 (`.mobi`, `.azw`, `.prc`, `.pdb`) with PalmDOC
  and HUFF/CDIC decompression, Kindle KF8 (`.azw3`), FictionBook, PDF through
  Qt PDF, comic archives (`.cbz`, `.cbt`, `.cb7`, `.cba`, and `.cbr` when a
  system extractor is present), plain text, Markdown, HTML and RTF.
- Format detection reads the file's content, not its extension, so a
  mislabelled book still opens.
- Table of contents, whole-book search, bookmarks and coloured highlights with
  notes, exportable as Markdown.
- Four colour schemes, adjustable font, size, line and paragraph spacing, page
  margin and maximum line length.
- Reading position is stored per book and keyed to the file's content, so
  moving or renaming a book keeps its position and notes.
- Books can be dropped onto the window.

### Distribution

- Portable single-file executables for Windows, macOS and Linux — no runtime,
  no installation.
- Windows installer with a wizard page where every one of the 22 file types is
  individually selectable, plus "Recommended", "All" and "None" buttons.
  Unattended installs are driven by `/ASSOC=`.
- The installer registers `OpenWithProgids`, `SupportedTypes` and
  `Capabilities` always, and claims a type's default handler only where none
  exists — Windows 10 and 11 do not permit more, and taking over an existing
  handler would be rude anyway.
- Portable mode via `--portable`, `--data-dir` or a `portable.txt` marker file
  beside the executable.
- Windows builds are **unsigned**; SmartScreen warns on first launch. Releases
  ship `SHA256SUMS.txt` for verification.

### Performance

- Images are decoded once and kept in a bounded LRU cache. Previously Qt's
  resource cache never saw them, because it only fills when the base
  implementation of `loadResource` runs, so every repaint re-decoded and
  rescaled every visible picture. On a 21 MB illustrated novel that was 303 ms
  per frame over an illustration; it is now 4 ms, with no frame below 30 fps
  where half of them used to be.
- Images are decoded straight to their target size through
  `QImageReader.setScaledSize`, which cut load time for that book from 2.85 s
  to 0.47 s.
- `apply_typography` no longer forces a full document relayout when neither the
  font nor the column width changed.
- The 48 MB cache budget was measured, not guessed: 24 MB dropped 39 frames of
  150 and 12 MB dropped 75, while more than 48 MB bought nothing.
- Background image prefetching was implemented as a measurement and then
  **rejected**: it would have removed 11 noticeable frames out of 7,426, and in
  the worst case could not have saved even half of a single slow frame.
  `tests/bench_prefetch.py` re-runs that analysis.
- The installer ships the directory build rather than the single file, because
  the single file unpacks itself on every launch: 351 ms to the first window
  instead of 854 ms.

### Security and robustness

A security and quality audit raised 16 findings; all were verified against the
source, fixed, and covered by regression tests.

- Cancelling a running load no longer aborts the process. Dropping the last
  reference to a live `QThread` made Qt terminate with `0xC0000409`; loading is
  now cancelled cooperatively and the thread released only once it has stopped.
- A hidden empty element no longer swallows the rest of a chapter. Elements
  such as `<img style="display:none"/>`, `<meta>` and `<input>` have no end tag,
  so the drop region they opened was never closed. Content lost to an unclosed
  region is now reported as a warning instead of vanishing silently.
- Archives are read under a 512 MB expansion budget, checked against both the
  declared and the actual size, so a small crafted file can no longer exhaust
  memory. MOBI's `huff_count` is validated against the records that exist.
- DRM detection evaluates `encryption.xml` per `EncryptedData` entry. A
  keyword search previously let any book combining font obfuscation with
  encrypted chapters through, which then rendered as garbage.
- XML with `<!ENTITY` declarations is refused, which closes entity-expansion
  bombs and XXE on every supported Python version rather than relying on the
  interpreter's libexpat.
- Damaged MOBI headers and malformed RTF produce a readable message instead of
  a traceback.
- A failure to write the reading position is reported once instead of being
  lost silently; the database opens with a busy timeout.
- The data directory is restricted to its owner: `0700`/`0600` on Unix, and an
  ACL naming only the owner and SYSTEM on Windows, which matters for portable
  installations inside shared folders.
- Image paths in HTML books are confined to the book's own directory using
  `commonpath` on resolved paths.
- External extractors are launched by absolute path with `--` separators, and
  extracted paths are verified to be inside the temporary directory.
- Dialogs and tooltips showing file names or book text render as plain text, so
  content cannot disguise itself as markup.
- Settings are range-checked rather than merely type-coerced, so a hand-edited
  configuration cannot produce an unusable window.
- A PDF that fails to open no longer leaves the application claiming a book is
  open.
- Zoom keys act on whatever view is active, PDF passwords are prompted for, the
  stored PDF zoom is restored, and the table of contents follows the reading
  position. Settings that were never read (`reading_mode`, `hyphenate`) were
  removed rather than left as an empty promise.

### Testing

- 174 automated tests, 34 of them driving the real window, including 51
  regression tests written for the audit findings.
- Test books are genuine files — a valid ZIP EPUB, a byte-correct PalmDB MOBI,
  a PDF with a consistent xref table.
- CI builds and smoke-tests on Windows, macOS and Linux, builds the Windows
  installer, and fails if a silent install and uninstall leaves registry
  entries behind.

### Known limitations

- The interface is German only; there is no translation layer yet.
- macOS and Linux executables are built and launched by CI on their own
  platforms, but were never used for actual reading there. Development happened
  on Windows, so on those two anything beyond "it starts" is untested.
- HUFF/CDIC decompression is tested against a purpose-built table, not against
  a commercially published book.
- AZW3/KF8 reconstruction is deliberately simplified and was tested only
  against self-generated files.
- DRM-protected books, KFX, and DjVu are out of scope.
