"""Register alternate sources and page references for the nanotube and triazole citations."""

MANIFEST = 'provenance/platform-presentation.v320.json'
MANIFEST_SHA256 = '63f61e1aa5e6b1b3c6c786e6d9798df5f1bbb5b4254f0272620d095b2f3f8224'
PREDECESSOR = '2f407cf7eb7e917124a3602fc040d20e24b6f5b7'
PRESENTATION_ID = 'PLATFORM-NANOTUBE-TRIAZOLE-ACCESS-20261228-v320'
HTML_PATHS = (
    'achievements/citations/extensions/index.html',
    'achievements/citations/international/index.html',
    'achievements/citations/openalex/index.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = ()
V319_ADDITIONS = {
    'provenance/platform-presentation.v319.json': ('f3092a76e07b74400f7cf09a7e285367a61a88778156ded5e18b6c0a30b8df2e', 18442),
    'scripts/nanotube_triazole_citations_publication.py': ('870671282145412c4268657552ccfd4c6997e8b58466955cfacd3206770f52a8', 1104),
}
