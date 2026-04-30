from jinja2 import Environment, FileSystemLoader


def create_index():
    env = Environment(loader=FileSystemLoader("templates/"))
    template = env.get_template("index_templ.html")
    result_html = template.render()
    f = open("HTML/index.html", "w", encoding="utf-8-sig")
    f.write(result_html)
    f.close()
