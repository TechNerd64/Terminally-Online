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
        
        if "." in text:
            base, ending = text.rsplit(".", 1)
            prefix = "." + ending
        else:
            base = text
            prefix = ""
            
        for domain in self.DOMAINS:
           if domain.startswith(prefix):
               suggestion = base + domain
               yield Completion(suggestion, start_position=-len(text))
            