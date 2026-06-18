from plugins.python_plugin import PythonPlugin
from plugins.java_plugin import JavaPlugin
from plugins.javascript_plugin import JavaScriptPlugin
from plugins.typescript_plugin import TypeScriptPlugin


LANGUAGE_PLUGINS = {

    ".py": PythonPlugin,

    ".java": JavaPlugin,

    ".js": JavaScriptPlugin,

    ".ts": TypeScriptPlugin

}