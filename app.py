from flask import Flask

app = Flask(__name__)

# контроллеры страниц
import controllers.index  # noqa: E402,F401
import controllers.tables  # noqa: E402,F401
import controllers.groups  # noqa: E402,F401
import controllers.reviews  # noqa: E402,F401
