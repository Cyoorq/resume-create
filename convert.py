import markdown
import os

def convert_md_to_html(md_file, css_file, template_file, output_file):
    if not os.path.exists(md_file):
        print(f"Error: {md_file} not found.")
        return

    with open(md_file, 'r', encoding='utf-8') as f:
        md_content = f.read()

    # Convert Markdown to HTML
    html_body = markdown.markdown(md_content, extensions=['extra', 'smarty'])

    css_content = ""
    if os.path.exists(css_file):
        with open(css_file, 'r', encoding='utf-8') as f:
            css_content = f.read()
    else:
        print(f"Warning: {css_file} not found. Using default empty style.")

    if os.path.exists(template_file):
        with open(template_file, 'r', encoding='utf-8') as f:
            template = f.read()
    else:
        # Fallback basic template
        template = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Resume</title>
    <style>
        {{CSS_CONTENT}}
    </style>
</head>
<body>
    <div class="container">
        {{HTML_BODY}}
    </div>
</body>
</html>
        """

    final_html = template.replace('{{CSS_CONTENT}}', css_content).replace('{{HTML_BODY}}', html_body)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(final_html)
    
    print(f"Successfully converted {md_file} to {output_file}")

if __name__ == "__main__":
    convert_md_to_html('resume.md', 'style.css', 'template.html', 'resume.html')
