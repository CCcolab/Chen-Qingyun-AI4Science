"""Document access to the small-ring papers and distinguish the two records without altering the OpenAlex sample."""

MANIFEST = 'provenance/platform-presentation.v268.json'
MANIFEST_SHA256 = 'e48794b885b05d4c76aa0c2361dcdeb5e9095bcaa280f99d0b49711c848b782c'
PREDECESSOR = '38095805d0a8c31d1689b469931131f822b593d2'
PRESENTATION_ID = 'PLATFORM-SMALL-RING-ACCESS-20261217-v268'
HTML_PATHS = ('achievements/citations/extensions/index.html', 'achievements/citations/openalex/index.html', 'index.html', 'topics/fluorinated-small-rings/index.html')
CHANGED_FILES = set(('site/achievements/citations/extensions/index.html', 'site/achievements/citations/openalex/index.html', 'site/index.html', 'site/topics/fluorinated-small-rings/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ()
V267_ADDITIONS = {
    'provenance/platform-presentation.v267.json': ('f5a9cdaf346731ff15891f4a67b90b6c95f5e1cc390464dec1022a5813781c2c', 21175),
    'scripts/epfl_citation_publication.py': ('0dd0ea5131ece12f27cf387c1a75494fea2bcfeb7b9b507c36f9566915c50bf4', 1187),
}
