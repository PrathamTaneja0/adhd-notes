"""Check that every sticker in the skill's stickers.md exists: one HEAD request per code, one line per code.

Usage: python tests/check_sticker_urls.py
Prints "OK code", or "FAIL code status content-type", and exits 1 if any sticker fails.
"""
import sys
import urllib.error
import urllib.request

from page_lint import STICKER_LIST, STICKER_PREFIX, load_sticker_codes


def check(code):
    """Return (ok, status, content type) for the sticker address of one code."""
    request = urllib.request.Request(f"{STICKER_PREFIX}{code}/512.gif", method="HEAD")
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            status, content_type = response.status, response.headers.get("Content-Type", "")
    except urllib.error.HTTPError as error:
        status, content_type = error.code, error.headers.get("Content-Type", "")
    except OSError as error:  # no answer at all: a network error or a timeout
        status, content_type = "no-response", str(getattr(error, "reason", error))
    return status == 200 and content_type.startswith("image/gif"), status, content_type


def main():
    failed = False
    for code in sorted(load_sticker_codes(STICKER_LIST)):
        ok, status, content_type = check(code)
        print(f"OK {code}" if ok else f"FAIL {code} {status} {content_type or '-'}")
        failed = failed or not ok
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
