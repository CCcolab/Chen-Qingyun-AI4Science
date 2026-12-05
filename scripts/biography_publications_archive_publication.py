"""Register the source-checked biography and publications archive."""

MANIFEST = 'provenance/platform-presentation.v169.json'
MANIFEST_SHA256 = 'fa1fcfafe75eda13faeaaa70dfb1fabf7d8d10bc14bdc68a9e25887c36e17c55'
PREDECESSOR = '2d813b4b17bc82d1292925b728d7fd89acdbff07'
PRESENTATION_ID = 'PLATFORM-BIOGRAPHY-PUBLICATIONS-ARCHIVE-20261205-v169'
HTML_PATHS = ('index.html', 'achievements/index.html', 'achievements/citations/index.html', 'achievements/citations/awards/index.html', 'achievements/citations/international/index.html', 'achievements/citations/extensions/index.html', 'people/index.html')
CHANGED_FILES = set(('site/index.html', 'site/achievements/index.html', 'site/achievements/citations/index.html', 'site/achievements/citations/awards/index.html', 'site/achievements/citations/international/index.html', 'site/achievements/citations/extensions/index.html', 'site/people/index.html', 'scripts/story_sources_publication.py'))
ADDED_SITE_PATHS = ('achievements/citations/publications/index.html',)
V168_ADDITIONS = {
    'provenance/platform-presentation.v168.json': ('7340f0a4ad1dcf2de9dfb3d76bd20c0c1875ac95728f2059650416c51ff3288e', 2105),
    'scripts/awards_archive_asset_identity_publication.py': ('3d153a2bfb6f1d30bb2c10ed8abe396a50ac07a41eb3a132d64901f980abeaa4', 705),
}
