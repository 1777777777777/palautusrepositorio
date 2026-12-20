from threading import Thread

from web import Pelipalvelin


class TestServer:
    ROBOT_LIBRARY_SCOPE = "SUITE"

    def __init__(self):
        self.server = None

    def start_test_server(self):
        self.server = Pelipalvelin(("127.0.0.1", 0))
        self.thread = Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()
        return f"http://127.0.0.1:{self.server.server_port}"

    def stop_test_server(self):
        if self.server is not None:
            self.server.shutdown()
            self.server.server_close()
            self.thread.join()
            self.server = None
