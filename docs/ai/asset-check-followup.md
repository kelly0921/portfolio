# Local asset verification follow-up

## Plan before changes

Base main `9898f2b3a3518ffb8375d0ef6d2e7158aa6a418a`. Reproduce the reported four photo failures using an HTML parser and Flask test client, preserve original application files, extend the check only if the missing coverage is real, then review and merge the verification receipt.

Research: [Flask static files](https://flask.palletsprojects.com/en/stable/quickstart/#static-files) and [Python HTMLParser](https://docs.python.org/3/library/html.parser.html) support requesting active local image tags without fetching remote content or interpreting commented-out markup as a rendered element.

## Finding

The earlier four-photo defect report was a false positive: duplicated paths appear in an HTML comment, while the active img tags use correct paths. All 27 active local image references across seven pages returned 200 with image content types. No photograph or application/template change is needed.

Extend the existing credential-free check to parse active img elements, reject missing/non-image local responses, and keep comments and external URLs outside that asset check. Preserve all Flask pins and the six independent historical variants. No deployment, browser, external map/CDN or Windows claim.

Acceptance: seven routes, stylesheet and all 27 active local img references passed using the original Python 3.10.22 compatibility environment and pinned dependencies. Removing one active image in a disposable copy caused the check to fail as intended. The four duplicated strings occur only in ignored comments. No original application, image, dependency or hosting file changed.
