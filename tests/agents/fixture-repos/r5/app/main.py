from app.web import App
from app import routes, scheduler


def create_app():
    app = App()
    routes.register(app)
    scheduler.start()
    return app
