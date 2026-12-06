# Templates

## Folder layout

Each template lives in its own folder, addressed by the three `Model` fields, and
must be named `dashboard.json.sample`:

```
dashboard-templates/          <- dashboard_templates_path
└── database/                 <- dashboard_type
    └── postgresql/           <- dashboard_name
        └── v13/              <- dashboard_version
            └── dashboard.json.sample
```

## Bundled templates

The repository ships sample dashboards in
[`dashboard-templates/database`](https://github.com/ZPascal/grafana_dashboard_templater/tree/main/dashboard-templates/database).
They are not included in the PyPI package, so copy the ones you need. You will
probably need to adjust the data source settings for your setup.

| `dashboard_name` | `dashboard_version` | Template values |
| --- | --- | --- |
| `postgresql` | `v13` | `app_name`, `prometheus_name` |
| `mariadb` | `v10` | `app_name`, `prometheus_name` |
| `redis` | `v7` | `app_name`, `prometheus_name` |

All three use `dashboard_type="database"`. `prometheus_name` is the Prometheus
`job` label to query, and `app_name` is used in the dashboard title.

## Writing your own

Export a dashboard from Grafana as JSON, save it as `dashboard.json.sample` in the
folder layout above, and replace the values you want to inject with Jinja2
expressions:

```json
{
  "title": "{{ app_name | capitalize }} Overview",
  "templating": {
    "list": [
      { "query": "label_values(up{job=\"{{ prometheus_name }}\"},instance)" }
    ]
  }
}
```

Any key you pass in `template_values` is available in the template, and all
[Jinja2 filters](https://jinja.palletsprojects.com/en/stable/templates/#builtin-filters)
work.

!!! note "Grafana's own `{{ }}` placeholders"
    Grafana uses `{{ ... }}` too, for example in `legendFormat`. Jinja2 treats
    those as template variables as well, so they must be escaped to reach
    Grafana: `{{ '{{instance}}' }}`, or wrap the section in
    `{% raw %}…{% endraw %}`. In [strict mode](index.md#strict-mode) (the
    default), an unescaped placeholder raises `jinja2.UndefinedError`, so you
    can't miss one. With `strict=False` it silently renders as an empty string.
