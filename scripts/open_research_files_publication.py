"""Register accessible literature links, spectra and crystal data for both topics."""

MANIFEST = 'provenance/platform-presentation.v325.json'
MANIFEST_SHA256 = '5d5adeefb655862ab37612e2887c33de31070f92df01f2d461b39fee329bbf55'
PREDECESSOR = '0d8a947e1892565c5488560df3fc8cea9396a4f7'
PRESENTATION_ID = 'PLATFORM-OPEN-RESEARCH-FILES-20261228-v325'
HTML_PATHS = (
    'topics/single-electron-transfer/selectivity.html',
    'topics/single-electron-transfer/references.html',
    'topics/fluoroporphyrins/isophlorin.html',
    'topics/fluoroporphyrins/references.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = ('assets/literature/op6b00312_si_001.pdf', 'assets/literature/op6b00312_si_001-p1.png', 'assets/literature/op6b00312_si_001-p2.png', 'assets/literature/op6b00312_si_001-p3.png', 'assets/literature/7157425.cif')
V324_ADDITIONS = {
    'provenance/platform-presentation.v324.json': ('926825becf46f7d391953003c5fbd5e5a654c8ce10cfe33b1c9918dc69a9b276', 27779),
    'scripts/hcfc_porphyrin_evidence_publication.py': ('57c6a3933709b6f058c4c7113841185d52ff20eaab101065808f0928f3dc9a2e', 1059),
}
