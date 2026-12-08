"""Consolidate the F-53 topic into four chapters and remove public line numbers."""

MANIFEST = 'provenance/platform-presentation.v202.json'
MANIFEST_SHA256 = '5a92476f01ab26ddce334bf6d535bcafc45d5e4e4e061670b6a89573202e7627'
PREDECESSOR = 'a904deded93c59f9849eacb0fbb0df8391ea372a'
PRESENTATION_ID = 'PLATFORM-F53-READING-CONSOLIDATION-20261208-v202'
HTML_PATHS = ('index.html', 'topics/f53/index.html')
CHANGED_FILES = set(('site/index.html', 'site/topics/f53/index.html', 'scripts/story_sources_publication.py', 'scripts/check_navigation.py', 'scripts/a01_publication_contract.py'))
ADDED_SITE_PATHS = ()
V201_ADDITIONS = {
    'provenance/platform-presentation.v201.json': ('a84324efccac036b0c517d1f062954188058113b320b2142a94e90785c5cc9dc', 2731),
    'scripts/f53_home_overview_publication.py': ('06f242611c9262ec5a22d361a2c297d56961da2ca998c9ac388e66e04c908110', 727),
}
