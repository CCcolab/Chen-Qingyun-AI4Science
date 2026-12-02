"""Register verified external citations on the A07 and A08 topic pages."""

MANIFEST = 'provenance/platform-presentation.v131.json'
MANIFEST_SHA256 = 'de0b3e6d0088b2f7e519d4bb3444c74aa0bfe20740d85f7c6449e10b2990aeed'
PREDECESSOR = 'cf9205d58f3879cf59852fbffcc3d8e708f9fa74'
PRESENTATION_ID = 'PLATFORM-RECENT-TOPIC-CITATIONS-20261202-v131'
HTML_PATHS = (
    'topics/single-electron-transfer/index.html',
    'topics/fluoroporphyrins/index.html',
)
CHANGED_FILES = {
    'scripts/story_sources_publication.py',
    'site/topics/fluoroporphyrins/index.html',
    'site/topics/single-electron-transfer/index.html',
}
V130_ADDITIONS = {
    'provenance/platform-presentation.v130.json': ('ddf8549aef882e854fe17b9ccecd631997694d931a1ac5f3de0558e576d2637d', 2308),
    'scripts/citation_copy_routing_publication.py': ('ec0a705d1c0c420724fe54afc13a66371c3120a00685933b00682b595beb913a', 744),
}
