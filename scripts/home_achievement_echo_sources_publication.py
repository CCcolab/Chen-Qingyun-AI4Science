"""Register the refined sources and award entries on the homepage."""

MANIFEST = 'provenance/platform-presentation.v133.json'
MANIFEST_SHA256 = 'eadbeae0e6e23d98d028feaae2a3a69aa162f74c8ac4a24fdad1c7ccf3e32404'
PREDECESSOR = '3e8b5ac9207814d5a0848130b21b665dfa8e64b3'
PRESENTATION_ID = 'PLATFORM-HOME-ACHIEVEMENT-ECHO-SOURCES-20261202-v133'
HTML_PATHS = ('index.html',)
CHANGED_FILES = {
    'scripts/story_sources_publication.py',
    'site/index.html',
}
V132_ADDITIONS = {
    'provenance/platform-presentation.v132.json': ('82fba8bc86a974caadfe73203c015d2d8e138411193a09577fa0cbb519992c23', 8831),
    'scripts/home_achievement_echo_publication.py': ('0ed1d21f7e200cefaa35065242b7e16711f3c77ec55eb93802e1f3699263bf6a', 725),
}
