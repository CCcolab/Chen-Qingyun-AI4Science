"""Register nanotube and triazole citations, topic links and archive counts."""

MANIFEST = 'provenance/platform-presentation.v319.json'
MANIFEST_SHA256 = 'f3092a76e07b74400f7cf09a7e285367a61a88778156ded5e18b6c0a30b8df2e'
PREDECESSOR = '0d5605cc79cf4853da3db1e605f0ed22b91d2a5d'
PRESENTATION_ID = 'PLATFORM-NANOTUBE-TRIAZOLE-CITATIONS-20261228-v319'
HTML_PATHS = (
    'achievements/citations/extensions/index.html',
    'achievements/citations/index.html',
    'achievements/citations/international/index.html',
    'achievements/citations/openalex/index.html',
    'achievements/index.html',
    'index.html',
    'topics/chen-reagent/applications.html',
    'topics/single-electron-transfer/chlorides.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = ()
V318_ADDITIONS = {
    'provenance/platform-presentation.v318.json': ('6c5a51e89829003f19d3c95c27525d71011575d6d65e871771a850a8730785bc', 9504),
    'scripts/a08_chapter_links_publication.py': ('733bedfd738dc6b70e041edd7662b4243bbdb90c051ff5d2df631dcf5eccc747', 780),
}
