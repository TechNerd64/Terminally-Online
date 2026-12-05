from prompt_toolkit.completion import Completer, Completion

class DomainCompleter(Completer):
    DOMAINS = [
        ".com",
        ".org",
        ".net",
        ".io",
        ".edu",
        ".gov",
        ".co",
        ".us",
        ".uk",
        ".ca",
        ".app",
    ]

    def get_completions(self, document, complete_event):
        text = document.text_before_cursor

        # Only auto-complete the domain ending
        
        if self.DOMAINS in text:
            return # Don't suggest if there's already a dot in the URL

        for domain in self.DOMAINS:
            if text:
                yield Completion(domain, start_position=0)
            