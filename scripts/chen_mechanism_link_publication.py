"""Register the clarified Chen reagent link on the homepage."""

MANIFEST = 'provenance/platform-presentation.v323.json'
MANIFEST_SHA256 = '099736d5162f0ebafbb9535f1284ed3ffbff90bff7d3e61847db6ebac2edbb87'
PREDECESSOR = 'dab893479d5140f77054e00b923943f213599f41'
PRESENTATION_ID = 'PLATFORM-CHEN-MECHANISM-LINK-20261228-v323'
HTML_PATHS = (
    'index.html',
)
CHANGED_FILES = {'site/' + path for path in HTML_PATHS} | {'scripts/story_sources_publication.py'}
ADDED_SITE_PATHS = ()
V322_ADDITIONS = {
    'provenance/platform-presentation.v322.json': ('0d0c983f8f3a625924bb60b85582df9700aeec9d2aff6a22e6a560379ceb72b0', 28793),
    'scripts/home_major_views_publication.py': ('6a4b44f594f7a9b1f3a863fe3899dc958dcd5176b8ae393cee3f4cacfdc1f323', 802),
}
