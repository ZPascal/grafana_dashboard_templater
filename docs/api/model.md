# Table of Contents

* [grafana\_dashboard.model](#grafana_dashboard.model)
  * [Model](#grafana_dashboard.model.Model)
    * [\_\_init\_\_](#grafana_dashboard.model.Model.__init__)

<a id="grafana_dashboard.model"></a>

# grafana\_dashboard.model

Model class for dashboard configuration.

<a id="grafana_dashboard.model.Model"></a>

## Model Objects

```python
class Model()
```

Store configuration for dashboard templating.

**Arguments**:

- `dashboard_templates_path` _str_ - Specify the template path for all dashboard's (default None)
- `dashboard_type` _str_ - Specify the dashboard type e.g. database (default None)
- `dashboard_name` _str_ - Specify the dashboard name e.g. postgres (default None)
- `dashboard_version` _str_ - Specify the dashboard version e.g. v13 (default None)

<a id="grafana_dashboard.model.Model.__init__"></a>

#### \_\_init\_\_

```python
def __init__(dashboard_templates_path: str = None,
             dashboard_type: str = None,
             dashboard_name: str = None,
             dashboard_version: str = None)
```

Initialize the Model with dashboard configuration.

