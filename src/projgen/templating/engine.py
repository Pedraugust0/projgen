from jinja2 import Environment, PackageLoader, select_autoescape

env = Environment(
    loader=PackageLoader("projgen"),
    autoescape=select_autoescape(),
    block_start_string="[!",
    block_end_string="!]",
    comment_start_string="[#",
    comment_end_string="#]",
    variable_start_string="[{",
    variable_end_string="}]",
)

template = env.get_template("teste.yaml")

print(template.render(jobs=False))
