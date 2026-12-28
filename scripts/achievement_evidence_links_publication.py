"""Register four-topic evidence notes, direct links and the COD 7103484 source file."""

MANIFEST = 'provenance/platform-presentation.v326.json'
MANIFEST_SHA256 = '33d83977effff0daeb2ac5adebb4626ad26b51d657bbcffec2796d1e84c1c650'
PREDECESSOR = '518f13e6edc51d30290b247d1487a90f144fc344'
PRESENTATION_ID = 'PLATFORM-ACHIEVEMENT-EVIDENCE-LINKS-20261229-v326'
HTML_PATHS = (
    'index.html',
    'research/media/index.html',
    'topics/chen-reagent/applications.html',
    'topics/chen-reagent/index.html',
    'topics/chen-reagent/mechanism.html',
    'topics/chen-reagent/references.html',
    'topics/chen-reagent/trifluoromethylation.html',
    'topics/f53/design.html',
    'topics/f53/legacy.html',
    'topics/f53/references.html',
    'topics/fluoroporphyrins/expansion.html',
    'topics/fluoroporphyrins/modification.html',
    'topics/fluoroporphyrins/references.html',
    'topics/perfluorosulfonates/index.html',
    'topics/single-electron-transfer/chlorides.html',
    'topics/single-electron-transfer/index.html',
    'topics/single-electron-transfer/references.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = ('assets/literature/7103484.cif',)
V325_ADDITIONS = {
    'provenance/platform-presentation.v325.json': ('5d5adeefb655862ab37612e2887c33de31070f92df01f2d461b39fee329bbf55', 22911),
    'scripts/open_research_files_publication.py': ('2aa743e831a1bfcc8838b3a7a483764b2960cd3348ca6fba49e2bdae16d53bef', 1177),
}
