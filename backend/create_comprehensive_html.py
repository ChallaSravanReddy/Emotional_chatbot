import json

# Comprehensive HTML dataset covering ALL tags
comprehensive_html = {
    "intents": [
        # Frames and iframes
        {
            "tag": "html_frame",
            "patterns": [
                "what is frame",
                "what is frame in html",
                "what is <frame>",
                "frame tag",
                "explain frame",
                "frameset tag"
            ],
            "responses": [
                "The <frame> tag was used to define a particular window (frame) within a <frameset>. However, <frame> is NOT supported in HTML5. Use <iframe> instead.\n\nExample (deprecated):\n<frameset cols='50%,50%'>\n  <frame src='page1.html'>\n  <frame src='page2.html'>\n</frameset>"
            ]
        },
        {
            "tag": "html_iframe",
            "patterns": [
                "what is iframe",
                "iframe tag",
                "how to embed website",
                "inline frame"
            ],
            "responses": [
                "The <iframe> tag specifies an inline frame to embed another document within the current HTML document.\n\nExample:\n<iframe src='https://example.com' width='600' height='400'></iframe>"
            ]
        },
        
        # All HTML5 semantic tags
        {
            "tag": "html_article",
            "patterns": ["article tag", "what is article", "<article>"],
            "responses": ["The <article> tag specifies independent, self-contained content like blog posts or news articles.\n\nExample:\n<article>\n  <h2>Article Title</h2>\n  <p>Article content...</p>\n</article>"]
        },
        {
            "tag": "html_aside",
            "patterns": ["aside tag", "what is aside", "<aside>"],
            "responses": ["The <aside> tag defines content aside from the main content (like a sidebar).\n\nExample:\n<aside>\n  <h4>Related Links</h4>\n  <ul><li>Link 1</li></ul>\n</aside>"]
        },
        {
            "tag": "html_details",
            "patterns": ["details tag", "what is details", "summary tag"],
            "responses": ["The <details> tag creates a disclosure widget that can be toggled open/closed.\n\nExample:\n<details>\n  <summary>Click to expand</summary>\n  <p>Hidden content here</p>\n</details>"]
        },
        {
            "tag": "html_figure",
            "patterns": ["figure tag", "figcaption tag", "what is figure"],
            "responses": ["The <figure> tag specifies self-contained content like illustrations or diagrams.\n\nExample:\n<figure>\n  <img src='pic.jpg' alt='Pic'>\n  <figcaption>Fig 1. Caption</figcaption>\n</figure>"]
        },
        {
            "tag": "html_main",
            "patterns": ["main tag", "what is main", "<main>"],
            "responses": ["The <main> tag specifies the main content of a document. There should be only one <main> element.\n\nExample:\n<main>\n  <h1>Main Content</h1>\n  <p>Primary content...</p>\n</main>"]
        },
        {
            "tag": "html_mark",
            "patterns": ["mark tag", "highlight text", "what is mark"],
            "responses": ["The <mark> tag defines marked/highlighted text.\n\nExample:\n<p>This is <mark>highlighted</mark> text.</p>"]
        },
        {
            "tag": "html_nav",
            "patterns": ["nav tag", "navigation tag", "what is nav"],
            "responses": ["The <nav> tag defines a set of navigation links.\n\nExample:\n<nav>\n  <a href='/home'>Home</a>\n  <a href='/about'>About</a>\n</nav>"]
        },
        {
            "tag": "html_section",
            "patterns": ["section tag", "what is section", "<section>"],
            "responses": ["The <section> tag defines a section in a document.\n\nExample:\n<section>\n  <h2>Section Title</h2>\n  <p>Section content...</p>\n</section>"]
        },
        {
            "tag": "html_time",
            "patterns": ["time tag", "what is time", "datetime attribute"],
            "responses": ["The <time> tag defines a specific time or date.\n\nExample:\n<time datetime='2024-12-03'>December 3, 2024</time>"]
        },
        
        # Form elements
        {
            "tag": "html_button",
            "patterns": ["button tag", "what is button", "html button"],
            "responses": ["The <button> tag defines a clickable button.\n\nExample:\n<button type='submit'>Click Me</button>"]
        },
        {
            "tag": "html_select",
            "patterns": ["select tag", "dropdown", "option tag"],
            "responses": ["The <select> tag creates a drop-down list.\n\nExample:\n<select>\n  <option value='1'>Option 1</option>\n  <option value='2'>Option 2</option>\n</select>"]
        },
        {
            "tag": "html_textarea",
            "patterns": ["textarea tag", "multiline input", "what is textarea"],
            "responses": ["The <textarea> tag defines a multi-line text input control.\n\nExample:\n<textarea rows='4' cols='50'>Enter text here</textarea>"]
        },
        {
            "tag": "html_label",
            "patterns": ["label tag", "what is label", "form label"],
            "responses": ["The <label> tag defines a label for form elements.\n\nExample:\n<label for='name'>Name:</label>\n<input type='text' id='name'>"]
        },
        {
            "tag": "html_fieldset",
            "patterns": ["fieldset tag", "legend tag", "group form elements"],
            "responses": ["The <fieldset> tag groups related elements in a form.\n\nExample:\n<fieldset>\n  <legend>Personal Info</legend>\n  <input type='text' name='name'>\n</fieldset>"]
        },
        
        # Media elements
        {
            "tag": "html_canvas",
            "patterns": ["canvas tag", "what is canvas", "draw graphics"],
            "responses": ["The <canvas> tag is used to draw graphics via JavaScript.\n\nExample:\n<canvas id='myCanvas' width='200' height='100'></canvas>"]
        },
        {
            "tag": "html_svg",
            "patterns": ["svg tag", "what is svg", "scalable vector graphics"],
            "responses": ["The <svg> tag defines Scalable Vector Graphics.\n\nExample:\n<svg width='100' height='100'>\n  <circle cx='50' cy='50' r='40' fill='red'/>\n</svg>"]
        },
        {
            "tag": "html_picture",
            "patterns": ["picture tag", "responsive images", "source tag"],
            "responses": ["The <picture> tag gives web developers more flexibility in specifying image resources.\n\nExample:\n<picture>\n  <source media='(min-width:650px)' srcset='large.jpg'>\n  <img src='small.jpg' alt='Image'>\n</picture>"]
        },
        
        # Text formatting
        {
            "tag": "html_abbr",
            "patterns": ["abbr tag", "abbreviation tag", "what is abbr"],
            "responses": ["The <abbr> tag defines an abbreviation or acronym.\n\nExample:\n<abbr title='HyperText Markup Language'>HTML</abbr>"]
        },
        {
            "tag": "html_code",
            "patterns": ["code tag", "display code", "what is code tag"],
            "responses": ["The <code> tag defines a piece of computer code.\n\nExample:\n<code>console.log('Hello');</code>"]
        },
        {
            "tag": "html_pre",
            "patterns": ["pre tag", "preformatted text", "what is pre"],
            "responses": ["The <pre> tag defines preformatted text (preserves spaces and line breaks).\n\nExample:\n<pre>\nText with\n  spaces    preserved\n</pre>"]
        },
        {
            "tag": "html_blockquote",
            "patterns": ["blockquote tag", "quote tag", "citation"],
            "responses": ["The <blockquote> tag specifies a section quoted from another source.\n\nExample:\n<blockquote cite='url'>\n  <p>Quoted text here.</p>\n</blockquote>"]
        },
        {
            "tag": "html_cite",
            "patterns": ["cite tag", "what is cite"],
            "responses": ["The <cite> tag defines the title of a creative work.\n\nExample:\n<p><cite>The Great Gatsby</cite> by F. Scott Fitzgerald</p>"]
        },
        {
            "tag": "html_del_ins",
            "patterns": ["del tag", "ins tag", "strikethrough", "inserted text"],
            "responses": ["The <del> tag defines deleted text (strikethrough), <ins> defines inserted text (underlined).\n\nExample:\n<p>Price: <del>$100</del> <ins>$80</ins></p>"]
        },
        {
            "tag": "html_sub_sup",
            "patterns": ["sub tag", "sup tag", "subscript", "superscript"],
            "responses": ["The <sub> tag defines subscript text, <sup> defines superscript.\n\nExample:\nH<sub>2</sub>O (water)\nE=mc<sup>2</sup> (Einstein)"]
        },
        
        # Meta and head elements
        {
            "tag": "html_meta",
            "patterns": ["meta tag", "metadata", "meta charset"],
            "responses": ["The <meta> tag provides metadata about the HTML document.\n\nExample:\n<meta charset='UTF-8'>\n<meta name='description' content='Page description'>\n<meta name='viewport' content='width=device-width'>"]
        },
        {
            "tag": "html_link",
            "patterns": ["link tag", "stylesheet link", "external resource"],
            "responses": ["The <link> tag defines the relationship between the current document and an external resource.\n\nExample:\n<link rel='stylesheet' href='styles.css'>"]
        },
        {
            "tag": "html_base",
            "patterns": ["base tag", "base url", "what is base"],
            "responses": ["The <base> tag specifies the base URL for all relative URLs in a document.\n\nExample:\n<base href='https://example.com/'>"]
        },
        
        # Lists
        {
            "tag": "html_dl",
            "patterns": ["dl tag", "description list", "dt tag", "dd tag"],
            "responses": ["The <dl> tag defines a description list. <dt> defines term, <dd> defines description.\n\nExample:\n<dl>\n  <dt>HTML</dt>\n  <dd>Markup language</dd>\n</dl>"]
        },
        
        # Tables
        {
            "tag": "html_table_advanced",
            "patterns": ["thead tag", "tbody tag", "tfoot tag", "table sections"],
            "responses": ["<thead> groups header content, <tbody> groups body content, <tfoot> groups footer content in a table.\n\nExample:\n<table>\n  <thead><tr><th>Name</th></tr></thead>\n  <tbody><tr><td>John</td></tr></tbody>\n</table>"]
        },
        {
            "tag": "html_colspan_rowspan",
            "patterns": ["colspan", "rowspan", "merge cells", "span cells"],
            "responses": ["colspan merges cells horizontally, rowspan merges cells vertically.\n\nExample:\n<table>\n  <tr>\n    <td colspan='2'>Spans 2 columns</td>\n  </tr>\n</table>"]
        },
        
        # Deprecated tags (important to know)
        {
            "tag": "html_deprecated",
            "patterns": ["deprecated tags", "obsolete tags", "font tag", "center tag"],
            "responses": ["Deprecated HTML tags (don't use): <font>, <center>, <strike>, <big>, <tt>, <frame>, <frameset>, <noframes>, <acronym>, <applet>, <basefont>, <dir>.\n\nUse CSS instead for styling!"]
        },
        
        # Global attributes
        {
            "tag": "html_data_attributes",
            "patterns": ["data attributes", "data-* attributes", "custom attributes"],
            "responses": ["Data attributes (data-*) allow you to store custom data on HTML elements.\n\nExample:\n<div data-user-id='123' data-role='admin'>User</div>"]
        },
        {
            "tag": "html_aria",
            "patterns": ["aria attributes", "accessibility", "aria-label"],
            "responses": ["ARIA attributes improve accessibility for users with disabilities.\n\nExample:\n<button aria-label='Close dialog'>X</button>"]
        }
    ]
}

# Save to file
with open("data/html_comprehensive.json", "w") as f:
    json.dump(comprehensive_html, f, indent=4)

print(f"Created comprehensive HTML dataset with {len(comprehensive_html['intents'])} intents!")
