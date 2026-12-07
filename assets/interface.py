
from prompt_toolkit.application import Application
from prompt_toolkit.layout import Layout, HSplit, Window
from prompt_toolkit.layout.controls import FormattedTextControl
from prompt_toolkit.widgets import TextArea
from prompt_toolkit.styles import Style
from prompt_toolkit.key_binding import KeyBindings
from assets.completer import  DomainCompleter

class TerminalInterface:

    def __init__(self):

        self.kb = KeyBindings()
        self.on_url_submit = lambda url: None

        # Address Bar
        self.address_bar = TextArea(
        prompt="Enter Website: ",
        height=1,
        multiline=False,
        completer=DomainCompleter(),
        complete_while_typing=True,
        key_bindings=self.kb
        )

        @self.kb.add("enter")
        def submit_url(event):
            url = self.address_bar.text.strip()

            if url:
                self.on_url_submit(url)
                self.address_bar.text = ""

        # Browser Display
        self.browser_content = FormattedTextControl(
            text="Terminally Online\nWaiting for webpage..."
        )

        self.browser_window = Window(
            content=self.browser_content,
            wrap_lines=False
        )

        # Status Bar
        self.status_content = FormattedTextControl(text="Ready | 0 FPS")

        self.status_bar = Window(content=self.status_content,height=1)

        # Combine Sections
        root = HSplit([
            self.browser_window,
            self.address_bar,
            self.status_bar
        ])

        self.application = Application(
            layout=Layout(
                root,
                focused_element=self.address_bar
            ),
            full_screen=True,
            style=Style.from_dict({
                "": "bg:#000000 #ffffff"
            })
        )

    def get_url(self):
        return self.address_bar.text
    def clear_address(self):
        self.address_bar.text = ""
    def update_browser(self, content):
        self.browser_content.text = content
    def update_status(self, content):
        self.status_content.text = content
    async def run(self):
        await self.application.run_async()
