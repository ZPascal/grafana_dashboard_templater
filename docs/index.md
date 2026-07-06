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
| Rendered template is not valid JSON | raises `ValueError` (`json.JSONDecodeError`) |
| `template_values` is empty | logs an error and exits the process (`sys.exit(1)`) |

## Next steps

- [Templates](templates.md): the bundled dashboards and how to write your own
- [API reference](api/dashboard.md)
- [Source and issues on GitHub](https://github.com/ZPascal/grafana_dashboard_templater)

## License

Apache 2.0
