"""Dashboard templating module."""
import os
import sys
import json
import logging
from typing import Dict
import tempfile

import jinja2

from .model import Model


class Dashboard:
    """Template the selected dashboard and return it as a dict.

    Args:
        dashboard_model (Model): Inject a dashboard object that includes all necessary values and information
        strict (bool): Raise an error if the template uses a variable that is not in the template values,
            instead of rendering it as an empty string (default True)

    Attributes:
        dashboard_model (Model): This is where we store the model
        strict (bool): This is where we store whether undefined template variables raise an error
        logging (logging.Logger): This is where we store the logger

    """

    def __init__(self, dashboard_model: Model, strict: bool = True):
        """Initialize the Dashboard with a model."""
        self.dashboard_model = dashboard_model
        self.strict = strict
        self.logging = logging.Logger

    def get_dashboard_json(self, template_values: Dict) -> Dict:
        """Template the selected dashboard and return it as a dictionary.

        Args:
            template_values (Dict): Specify the inserted templating values as dict

        Raises:
            jinja2.TemplateNotFound: Jinja2 template not found
            jinja2.UndefinedError: The template uses a variable that is not in the template values (strict mode only)

        Returns:
            json_dashboard (Dict): Returns the dashboard as dict

        """
        env = jinja2.Environment(
            loader=jinja2.FileSystemLoader("/"),
            undefined=jinja2.StrictUndefined if self.strict else jinja2.Undefined,
        )

        try:
            logging.info("Load the config template.")
            template_dashboard = env.get_template(
                Dashboard.__get_dashboard_template(self)
            )
        except jinja2.TemplateNotFound as e:
            logging.error(f"Can not find the config template: {e} .")
            raise e

        if len(template_values) == 0:
            logging.error("Please define templating values.")
            sys.exit(1)

        with tempfile.NamedTemporaryFile() as tmp_file:
            self.__write_tmp_dashboard_json(
                tmp_file.name, template_dashboard, template_values
            )
            return self.__get_dashboard_json(tmp_file.name)

    @staticmethod
    def __write_tmp_dashboard_json(
        temp_path: str, template_dashboard: jinja2.Template, template_values: Dict
    ):
        """Write a templated dashboard JSON to a temporary file.

        Args:
            temp_path (str): Specify the temporary path as string
            template_dashboard (jinja2.Template): Specify the Jinja2 templated dashboard
            template_values (Dict): Specify the template values

        Raises:
            FileNotFoundError: The corresponding temporary file is not available
            ValueError: There is an error inside the values
            AttributeError: You missed to add a specific attribute
            jinja2.UndefinedError: The template uses a variable that is not in the template values (strict mode only)

        Returns:
            None

        """
        try:
            fw = open(temp_path, "w")
            fw.write(template_dashboard.render(template_values))
            fw.close()
        except (FileNotFoundError, ValueError, AttributeError) as e:
            logging.error(f"Please, check the error: {e} .")
            raise e
        except jinja2.UndefinedError as e:
            logging.error(
                f"Missing template value: {e} . Pass it in the template values, or escape it if it "
                "is a Grafana placeholder, e.g. {{ '{{ label }}' }} ."
            )
            raise e

    @staticmethod
    def __get_dashboard_json(temp_path: str) -> Dict:
        """Get the templated dashboard JSON as a dictionary.

        Args:
            temp_path (str): Specify the temporary path as string

        Raises:
            FileNotFoundError: The corresponding temporary file is not available
            ValueError: There is an error inside the values

        Returns:
            json_dashboard (Dict): Returns the dashboard JSON as dict

        """
        try:
            with open(temp_path) as file:
                json_dashboard: Dict = json.load(file)
        except (FileNotFoundError, ValueError) as e:
            logging.error(f"Please, check the error: {e} .")
            raise e

        return json_dashboard

    def __get_dashboard_template(self) -> str:
        """Get the path of the dashboard template.

        Returns:
            full_dashboard_path (str): Returns the full dashboard path

        """
        full_dashboard_path: str = (
            f"{self.dashboard_model.dashboard_templates_path}{os.sep}"
            f"{self.dashboard_model.dashboard_type}{os.sep}"
            f"{self.dashboard_model.dashboard_name}{os.sep}"
            f"{self.dashboard_model.dashboard_version}{os.sep}dashboard.json.sample"
        )

        return full_dashboard_path
