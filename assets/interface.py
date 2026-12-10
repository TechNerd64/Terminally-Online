
from prompt_toolkit.application import Application
from prompt_toolkit.layout import Layout, HSplit, Window
from prompt_toolkit.layout.controls import FormattedTextControl
from prompt_toolkit.widgets import TextArea
from prompt_toolkit.styles import Style
from prompt_toolkit.key_binding import KeyBindings
from prompt_toolkit.output import ColorDepth
from prompt_toolkit.mouse_events import MouseButton, MouseEventType

from assets.completer import DomainCompleter

class BrowserControl(FormattedTextControl):

    def __init__(self, text, on_scroll, on_click):
        super().__init__(text=text)
        self.on_scroll = on_scroll
        self.on_click = on_click

    def mouse_handler(self, mouse_event):

        if mouse_event.event_type == MouseEventType.SCROLL_UP:
            self.on_scroll("up")
            return None

        elif mouse_event.event_type == MouseEventType.SCROLL_DOWN:
            self.on_scroll("down")
            return None

        elif (
            mouse_event.event_type == MouseEventType.MOUSE_UP
            and mouse_event.button == MouseButton.LEFT
        ):
            self.on_click(mouse_event.position.x, mouse_event.position.y)
            return None

        return NotImplemented

class TerminalInterface:

    def __init__(self):

        self.kb = KeyBindings()
        self.on_url_submit = lambda url: None
        self.on_scroll = lambda direction: None
        self.on_click = lambda x, y: None

        # Address Bar
        self.address_bar = TextArea(
            prompt="Enter Website: ",
            height=1,
            multiline=False,
            completer=DomainCompleter(),
            complete_while_typing=True
        )

        @self.kb.add("enter")
        def submit_url(event):
            url = self.address_bar.text.strip()

            if url:
                self.on_url_submit(url)
                self.address_bar.text = ""

        # Browser Display
        self.browser_content = BrowserControl(
            text="Terminally Online\nWaiting for webpage...",
            on_scroll=lambda direction: self.on_scroll(direction),
            on_click=lambda x, y: self.on_click(x, y)
        )
        self.browser_window = Window(content=self.browser_content,wrap_lines=False)

        # Status Bar
        self.status_content = FormattedTextControl(text="Ready | 0 FPS")
        self.status_bar = Window(content=self.status_content,height=1)

        # FPS Bar
        self.fps_content = FormattedTextControl(text="Ready | 0 FPS")
        self.fps_bar = Window(content=self.fps_content,height=1)
        

        

        # Combine Sections
        root = HSplit([
            self.browser_window,
            self.address_bar,
            self.status_bar,
            self.fps_bar
        ])

        self.application = Application(
            layout=Layout(
                root,
                focused_element=self.address_bar
            ),
            full_screen=True,
            color_depth=ColorDepth.TRUE_COLOR,
            style=Style.from_dict({
                "": "#ffffff"
            }),
            key_bindings=self.kb,
            enable_page_navigation_bindings=True,
            mouse_support=True
        )

    def get_url(self):
        return self.address_bar.text

    def clear_address(self):
        self.address_bar.text = ""

    def update_browser(self, content):
        self.browser_content.text = content
        self.application.invalidate()

    def update_status(self, content):
        self.status_content.text = content
        self.application.invalidate()

    def update_fps(self, content):
        self.fps_content.text = content
        self.application.invalidate()

    async def run(self):
        await self.application.run_async()
