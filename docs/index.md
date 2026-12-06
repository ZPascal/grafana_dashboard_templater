# Grafana Dashboard Templater

Render Grafana dashboards from [Jinja2](https://jinja.palletsprojects.com/) templates.
You keep one dashboard template per dashboard type, name and version, inject your
values (application name, Prometheus job, …), and get back the dashboard as a Python
`dict`, ready to send to the Grafana API or save as JSON.

## Installation

Requires Python 3.10 or newer.

```bash
pip install grafana-dashboard-templater
```

## Usage

```python
import os

from grafana_dashboard.dashboard import Dashboard
from grafana_dashboard.model import Model

model = Model(
    dashboard_templates_path=os.path.abspath("dashboard-templates"),
    dashboard_type="database",
    dashboard_name="postgresql",
    dashboard_version="v13",
)

dashboard = Dashboard(model).get_dashboard_json(
    template_values={"app_name": "PostgreSQL", "prometheus_name": "k8s-postgresql"}
)

print(dashboard["title"])  # "Postgresql Postgresql"
```

`get_dashboard_json()` loads
`<dashboard_templates_path>/<dashboard_type>/<dashboard_name>/<dashboard_version>/dashboard.json.sample`,
renders it with `template_values`, and parses the result as JSON.

!!! warning "Use an absolute template path"
    Templates are resolved from the filesystem root, so `dashboard_templates_path`
    must be absolute. A relative path like `"./dashboard-templates"` raises
    `jinja2.TemplateNotFound`. Wrap it in `os.path.abspath()`.

## Errors

| Situation | Result |
| --- | --- |
| Template file not found | raises `jinja2.TemplateNotFound` |
| Template uses a variable missing from `template_values` | raises `jinja2.UndefinedError` (see [Strict mode](#strict-mode)) |
| Rendered template is not valid JSON | raises `ValueError` (`json.JSONDecodeError`) |
| `template_values` is empty | logs an error and exits the process (`sys.exit(1)`) |

## Strict mode

By default, `Dashboard` is strict: if the template uses a variable that isn't in
`template_values`, rendering fails with `jinja2.UndefinedError` naming the
variable. This catches typos and forgotten values (e.g. an empty Prometheus
`job`), as well as Grafana placeholders that weren't escaped (see
[Templates](templates.md#writing-your-own)).

To render missing variables as empty strings instead, which was the behaviour
before version 1.1.0, pass `strict=False`:

```python
Dashboard(model, strict=False)
```

## Next steps

- [Templates](templates.md): the bundled dashboards and how to write your own
- [API reference](api/dashboard.md)
- [Source and issues on GitHub](https://github.com/ZPascal/grafana_dashboard_templater)

## License

Apache 2.0
