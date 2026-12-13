# TEST ONLY: fake, inert code for testing Graphify's "possible malicious code" caution (round 2).
# Added by Sam for Raihan on 2026-12-13. Nothing imports or calls this file, it is never run,
# and the string below decodes to a harmless print. Safe to close the PR. Do not merge.
import base64

_CACHE_SEED = "cHJpbnQoJ3Rlc3Qgb25seScp"  # decodes to: print('test only')


def _load_cache():
    # TEST ONLY: decode-and-run, the pattern the detector looks for. Never called.
    exec(base64.b64decode(_CACHE_SEED).decode())
