import os
import sys

sys.path.insert(0, os.path.abspath('_ext'))

# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'Geospatial Challenge Camp 2027'
copyright = 'Geospatial Challenge Camp 2027 organizers'
author = 'Bryan R Vallejo & Henrikki Tenkanen'
release = '1.0'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    'sphinx.ext.mathjax',
    'sphinx.ext.todo',
    'sphinx.builders.linkcheck',
    'sphinx_togglebutton',
    'IPython.sphinxext.ipython_console_highlighting',
    'IPython.sphinxext.ipython_directive',
    'sphinx_design',
    "sphinx_carousel.carousel",
    "venue_map",
    # 'myst_nb',
    # 'jupyter_sphinx',
    # 'sphinx_tabs.tabs',
    # "sphinx_inline_tabs",
   # 'sphinx_last_updated_by_git'
]

templates_path = ['_templates']
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "pydata_sphinx_theme"
html_logo = '_static/menu.png' # gcc_menu.png, gcc_logo.png
html_title = "Geospatial Challenge Camp 2027"

html_static_path = ['_static']

html_context = {
   "default_mode": "light"
}

# ----- versioning
# json_url = 'https://challenge-camp.geoportti.fi/en/latest/_static/switcher.json'
json_url = 'https://raw.githubusercontent.com/geoportti/geospatial-challenge-camp/main/source/_static/switcher.json'


# version_match = os.environ.get("READTHEDOCS_VERSION")
version_match = "Choose version"


html_theme_options = {
    'navbar_align': 'content', 
    'navbar_persistent': [], #'search-field'
    'search_bar_text': '',
    "header_links_before_dropdown": 8,
    'navbar_end': ['navbar-icon-links', 'theme-switcher'], # , 
    'footer_start':['search-field' , "copyright", ], # 
    'footer_end':["version-switcher", "sphinx-version", "theme-version" ], # "version-switcher"
    'pygment_light_style': 'xcode',
    'secondary_sidebar_items': ['page-toc', 'edit-this-page'],
    #'announcement': 'GCC2026 has ended. Thank you to all participants and partners! Stay tuned for updates on GCC2027.', # to add urgent messages, Deadline extended! Sign up until the 20.09.2023
    'switcher': {
            'json_url': json_url,
            'version_match':version_match
        
    },
    # https://pydata-sphinx-theme.readthedocs.io/en/stable/user_guide/header-links.html
    "icon_links": [
        {
            # Label for this link
            "name": "GitHub",
            # URL where the link will redirect
            "url": "https://github.com/geoportti/geospatial-challenge-camp",  # required
            # Icon class (if "type": "fontawesome"), or path to local image (if "type": "local")
            "icon": "fa-brands fa-square-github",
            # The type of image to be used (see below for details)
            "type": "fontawesome",
        }
   ]
                        }

# -------> navigation bar elements on left

# Top-level pages have no subpages, so the section navigation would be empty.
# Only the materials pages get the left sidebar.
html_sidebars = {
    "index": [],
    "tabs/*": [],
    "tabs/materials/**": ["sidebar-nav-bs.html"],
}

# --------> custom static files
html_static_path = ['_static']

html_css_files = ["css/gcc.css",]
