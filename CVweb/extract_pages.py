import os
import re

base_dir = r"c:\Users\GAMESCASH-PC\OneDrive\Desktop\RaR\my project\My work\CVweb"
index_path = os.path.join(base_dir, "index.html")

with open(index_path, "r", encoding="utf-8") as f:
    content = f.read()

# Generate new navs
new_nav_links = {
    "Accueil": "index.html",
    "À Propos": "À Propos.html",
    "CV": "CV.html",
    "Services": "Services.html",
    "Portfolio": "Portfolio.html",
    "Offres": "Offres.html",
    "Contact": "Contact.html"
}

def generate_nav(active_name):
    nav_html = '<nav class="navbar">\n'
    for name, link in new_nav_links.items():
        active_str = ' class="active"' if name == active_name else ''
        nav_html += f'            <a href="{link}"{active_str}>{name}</a>\n'
    nav_html += '        </nav>'
    return nav_html

nav_pattern = r'<nav class="navbar">.*?</nav>'

section_bounds = [
    ("Accueil", "<!-- Section Accueil -->", "<!-- Section À Propos -->"),
    ("À Propos", "<!-- Section À Propos -->", "<!-- Section CV -->"),
    ("CV", "<!-- Section CV -->", "<!-- Section Services -->"),
    ("Services", "<!-- Section Services -->", "<!-- Section Portfolio -->"),
    ("Portfolio", "<!-- Section Portfolio -->", "<!-- Section Offres -->"),
    ("Offres", "<!-- Section Offres -->", "<!-- Section Contact -->"),
    ("Contact", "<!-- Section Contact -->", "<!-- Footer -->"),
]

for name, start_tag, end_tag in section_bounds:
    if name == "Accueil": continue
    
    # 1. extract head up to nav
    head_part = content[:content.find('<nav class="navbar">')]
    # 2. after nav up to section
    after_nav = content[re.search(nav_pattern, content, re.DOTALL).end() : content.find('<!-- Section Accueil -->')]
    # 3. extract section
    sec_content = content[content.find(start_tag) : content.find(end_tag)]
    # 4. extract footer
    footer_part = content[content.find("<!-- Footer -->"):]
    
    file_content = head_part + generate_nav(name) + after_nav + sec_content + "\n    " + footer_part
    
    filepath = os.path.join(base_dir, new_nav_links[name])
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(file_content)

# Modify index.html
head_part = content[:content.find('<nav class="navbar">')]
after_nav = content[re.search(nav_pattern, content, re.DOTALL).end() : content.find('<!-- Section Accueil -->')]
home_content = content[content.find("<!-- Section Accueil -->") : content.find("<!-- Section À Propos -->")]
footer_part = content[content.find("<!-- Footer -->"):]

index_new_content = head_part + generate_nav("Accueil") + after_nav + home_content + "\n    " + footer_part

with open(index_path, "w", encoding="utf-8") as f:
    f.write(index_new_content)

print("Split operation completed successfully.")
