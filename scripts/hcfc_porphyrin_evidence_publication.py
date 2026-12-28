"""Register the HCFC-123 coupling and two-NH porphyrin evidence in the two topics."""

MANIFEST = 'provenance/platform-presentation.v324.json'
MANIFEST_SHA256 = '926825becf46f7d391953003c5fbd5e5a654c8ce10cfe33b1c9918dc69a9b276'
PREDECESSOR = '9de553fd694d20c38dfb3a58718e173b79a3eee4'
PRESENTATION_ID = 'PLATFORM-HCFC-PORPHYRIN-EVIDENCE-20261228-v324'
HTML_PATHS = (
    'topics/single-electron-transfer/index.html',
    'topics/single-electron-transfer/selectivity.html',
    'topics/single-electron-transfer/references.html',
    'topics/fluoroporphyrins/index.html',
    'topics/fluoroporphyrins/isophlorin.html',
    'topics/fluoroporphyrins/references.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = ()
V323_ADDITIONS = {
    'provenance/platform-presentation.v323.json': ('099736d5162f0ebafbb9535f1284ed3ffbff90bff7d3e61847db6ebac2edbb87', 3212),
    'scripts/chen_mechanism_link_publication.py': ('128636a2e0efc92a88ec3e9d179d73c0518ee81bb0d455413b9b2c2df7b5e805', 752),
}
