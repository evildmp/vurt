import os
import sys

sys.path.insert(0, os.path.abspath("../extensions"))

html_title = full_title = project = 'Daniele Procida'
copyright = 'Daniele Procida'
author = 'Daniele Procida'


# General configuration
extensions = ["sphinx_design", "atomfeed"]

templates_path = ['../_templates']

exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', 'env', 'furo']


# Options for HTML output

html_theme = 'furo'

html_permalinks_icon = "¶"

html_sidebars = {
    "**": [
        "sidebar/scroll-start.html",
        "sidebar/brand.html",
        "sidebar/navigation.html",
        "sidebar/ethical-ads.html",
        "sidebar/scroll-end.html",
    ]
}

html_theme_options = {
    "sidebar_hide_name": True,
    "top_of_page_buttons": [],
}

html_static_path = ['../_static']
html_css_files = [
    "vurt.css",
]

spelling_lang = tokenizer_lang = "en_GB"

# Atom feed configuration
atom_feed_base_url = "https://vurt.org"
atom_feed_source = "articles/index"
atom_feed_author = author
